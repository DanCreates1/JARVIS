"""Read-only snapshots from the canonical, owner-partitioned Core stores."""

from __future__ import annotations

import asyncio
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Annotated, Self

from pydantic import Field, model_validator

from jarvis.briefing import Entry, Section, excerpt
from jarvis.calendar.models import CalendarWindow
from jarvis.core.models import CoreModel, Identifier
from jarvis.memory.models import MemoryState
from jarvis.memory.sqlite_memory import SQLiteMemoryStore
from jarvis.planning.projects import ProjectReview
from jarvis.planning.sqlite_store import SQLiteTaskStore
from jarvis.proactivity.models import ProactivityRule, ProposalSource, RuleStatus
from jarvis.proactivity.policy import HostProactivityPolicy
from jarvis.proactivity.runner_models import LocalNotification
from jarvis.proactivity.runner_store import SQLiteProactivityRunnerStore
from jarvis.proactivity.sqlite_store import SQLiteProactivityStore

BRIEFING_FEATURE = "daily.briefing"
REMINDER_FEATURE = "calendar.reminder"


class Selection(CoreModel):
    memory: Annotated[tuple[Identifier, ...], Field(max_length=3)] = ()
    tasks: Annotated[tuple[Identifier, ...], Field(max_length=3)] = ()
    reminders: Annotated[tuple[Identifier, ...], Field(max_length=3)] = ()
    scheduled_candidate: Identifier | None = None

    @model_validator(mode="after")
    def unique_selection(self) -> Self:
        if any(len(set(ids)) != len(ids) for ids in (self.memory, self.tasks, self.reminders)):
            raise ValueError("Duplicate source selection.")
        return self


def _observed(entries: list[Entry], omissions: Counter[str], observed_at: datetime) -> Section:
    state = "observed" if entries else "unavailable" if omissions else "empty"
    return Section(
        state=state,
        freshness="local_snapshot",
        observed_at=observed_at,
        entries=tuple(entries),
        omissions=dict(omissions),
        origin="local_core",
    )


class LocalBriefingSources:
    def __init__(
        self,
        database: Path,
        *,
        host: str,
        policy: HostProactivityPolicy,
        runner_enabled: bool,
    ) -> None:
        self.database = database
        self.host = host
        self.policy = policy
        self.runner_enabled = runner_enabled

    async def memory(self, selection: Selection) -> Section:
        now = datetime.now(UTC)
        entries: list[Entry] = []
        omissions: Counter[str] = Counter()
        async with SQLiteMemoryStore(self.database, read_only=True, busy_timeout_ms=1000) as store:
            for identifier in selection.memory:
                item = await store.get(host_id=self.host, memory_id=identifier)
                if item is None or item.state is not MemoryState.COMMITTED:
                    omissions["unavailable"] += 1
                elif item.expires_at is not None and item.expires_at <= now:
                    omissions["expired"] += 1
                elif item.conflict_ids:
                    omissions["unresolved_conflict"] += 1
                elif item.is_derived:
                    omissions["derived_memory"] += 1
                else:
                    text, clipped = excerpt(item.content)
                    entries.append(
                        Entry(
                            citation=f"memory:{item.id}@{item.version}",
                            text=text,
                            excerpted=clipped,
                        )
                    )
        return _observed(entries, omissions, now)

    async def tasks(self, selection: Selection) -> Section:
        now = datetime.now(UTC)
        entries: list[Entry] = []
        omissions: Counter[str] = Counter()
        async with SQLiteTaskStore(self.database, read_only=True, busy_timeout_ms=1000) as store:
            for identifier in selection.tasks:
                task = await store.get_task(host_id=self.host, task_id=identifier)
                if task is None or task.graph.host_id != self.host or task.graph.id != identifier:
                    omissions["unavailable"] += 1
                    continue
                text, clipped = excerpt(task.graph.objective)
                project = next(
                    (node for node in task.graph.nodes if node.handler == "project.review"), None
                )
                checklist = None
                if project is not None:
                    review = ProjectReview.model_validate(project.arguments.get("project"))
                    if review.owner != self.host:
                        omissions["unavailable"] += 1
                        continue
                    checklist = dict(Counter(item.status for item in review.items))
                entries.append(
                    Entry(
                        citation=f"task:{task.graph.id}@{task.version}",
                        text=text,
                        excerpted=clipped,
                        status=task.status.value,
                        supplied_checklist=checklist,
                    )
                )
        return _observed(entries, omissions, now)

    def _allows(self, feature: str) -> bool:
        return (
            self.runner_enabled and self.policy.enabled and feature in self.policy.enabled_features
        )

    async def _notice(
        self,
        runner: SQLiteProactivityRunnerStore,
        rules: SQLiteProactivityStore,
        candidate: str,
        feature: str,
        now: datetime,
    ) -> tuple[LocalNotification, ProactivityRule] | None:
        notices = await runner.list_notifications(
            host_id=self.host, candidate_id=candidate, active_only=True, local_only=True, limit=1
        )
        if not notices:
            return None
        notice = notices[0]
        if notice.feature != feature or not notice.available_at <= now < notice.expires_at:
            return None
        rule = await rules.get_rule(host_id=self.host, rule_id=notice.rule_id)
        if (
            rule is None
            or rule.status is not RuleStatus.ACTIVE
            or rule.proposal.feature != feature
            or rule.proposal.provenance.source_type is not ProposalSource.HOST
            or rule.proposal.expires_at <= now
            or self.policy.is_quiet_time(rule, at=now)
        ):
            return None
        return notice, rule

    async def schedule_allows(self, candidate: str) -> bool:
        if not self._allows(BRIEFING_FEATURE):
            return False
        async with (
            asyncio.timeout(5),
            SQLiteProactivityRunnerStore(
                self.database, read_only=True, busy_timeout_ms=1000
            ) as runner,
            SQLiteProactivityStore(self.database, read_only=True, busy_timeout_ms=1000) as rules,
        ):
            return (
                await self._notice(runner, rules, candidate, BRIEFING_FEATURE, datetime.now(UTC))
                is not None
            )

    async def reminders(self, selection: Selection, window: CalendarWindow) -> Section:
        if not self._allows(REMINDER_FEATURE):
            return Section(state="unavailable", omissions={"disabled": len(selection.reminders)})
        now = datetime.now(UTC)
        entries: list[Entry] = []
        omissions: Counter[str] = Counter()
        async with (
            SQLiteProactivityRunnerStore(
                self.database, read_only=True, busy_timeout_ms=1000
            ) as runner,
            SQLiteProactivityStore(self.database, read_only=True, busy_timeout_ms=1000) as rules,
        ):
            for identifier in selection.reminders:
                selected = await self._notice(runner, rules, identifier, REMINDER_FEATURE, now)
                if selected is None:
                    omissions["unavailable"] += 1
                    continue
                notice, rule = selected
                if not window.start <= notice.available_at < window.end:
                    omissions["outside_day"] += 1
                    continue
                text, clipped = excerpt(rule.proposal.title)
                entries.append(
                    Entry(
                        citation=f"reminder:{notice.candidate_id}@{notice.dispatch_version}",
                        text=text,
                        excerpted=clipped,
                        status="ready",
                        starts_at=notice.available_at,
                    )
                )
        return _observed(entries, omissions, now)
