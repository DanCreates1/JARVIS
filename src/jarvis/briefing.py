"""Deterministic projection of explicitly selected evidence for the local owner."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable, Mapping
from datetime import UTC, date, datetime, time, timedelta
from enum import StrEnum
from typing import Literal
from zoneinfo import ZoneInfo

from jarvis.calendar.models import CalendarError, CalendarWindow
from jarvis.calendar.service import CalendarService, conflicts
from jarvis.core.models import CoreModel
from jarvis.email.models import EmailError
from jarvis.email.service import EmailService

ENTRY_LIMIT = 4
TEXT_LIMIT = 160


class Source(StrEnum):
    CALENDAR = "calendar"
    EMAIL = "email"
    MEMORY = "memory"
    TASKS = "tasks_and_projects"
    REMINDERS = "reminders"
    GARMIN = "garmin"
    WEATHER = "weather"
    NEWS = "news"


OPTIONAL = frozenset({Source.GARMIN, Source.WEATHER, Source.NEWS})


class Entry(CoreModel):
    citation: str
    text: str
    excerpted: bool = False
    status: str | None = None
    starts_at: datetime | None = None
    ends_at: datetime | None = None
    all_day: bool | None = None
    busy_conflict: bool | None = None
    supplied_checklist: dict[Literal["todo", "done", "blocked"], int] | None = None


class Section(CoreModel):
    state: Literal["observed", "empty", "unavailable", "stale", "timed_out", "not_selected"]
    freshness: Literal["unknown", "local_snapshot"] | None = None
    observed_at: datetime | None = None
    entries: tuple[Entry, ...] = ()
    omissions: dict[str, int] | None = None
    origin: Literal["local_export", "local_core", "google_primary", "gmail"] | None = None


class Briefing(CoreModel):
    day: date
    timezone: str
    window: CalendarWindow
    sections: dict[Source, Section]
    destination: Literal["local_terminal"] = "local_terminal"
    cost_usd: Literal[0] = 0

    def counts(self) -> dict[str, object]:
        return {
            "sections": {
                name: {
                    "state": section.state,
                    "entries": len(section.entries),
                    "busy_conflicts": sum(entry.busy_conflict is True for entry in section.entries),
                    "omissions": section.omissions or {},
                }
                for name, section in self.sections.items()
            },
            "cost_usd": self.cost_usd,
        }


Reader = Callable[[], Awaitable[Section]]


def day_window(day: date, zone: ZoneInfo) -> CalendarWindow:
    start = datetime.combine(day, time.min, tzinfo=zone)
    end = datetime.combine(day + timedelta(days=1), time.min, tzinfo=zone)
    return CalendarWindow(start=start, end=end)


def excerpt(text: str, *, limit: int = TEXT_LIMIT) -> tuple[str, bool]:
    """Flatten formatting for display and disclose any shortening."""
    flattened = " ".join(text.split())
    return flattened[:limit], len(flattened) > limit


async def calendar_section(
    service: CalendarService, window: CalendarWindow, zone: ZoneInfo
) -> Section:
    snapshot = await service.read(window)
    if snapshot.freshness(datetime.now(UTC)) == "stale":
        return Section(state="stale")
    active = sorted(
        (event for event in snapshot.events if not event.cancelled),
        key=lambda event: (event.start, event.end, event.occurrence_id),
    )
    entries = []
    for event in active[:ENTRY_LIMIT]:
        text, clipped = excerpt(event.title)
        overlap = CalendarWindow(
            start=max(event.start, window.start), end=min(event.end, window.end)
        )
        entries.append(
            Entry(
                citation=f"calendar:{snapshot.source_id}/{event.occurrence_id}",
                text=text,
                excerpted=clipped,
                starts_at=event.start.astimezone(zone),
                ends_at=event.end.astimezone(zone),
                all_day=event.all_day,
                busy_conflict=event.busy
                and bool(conflicts(snapshot.events, overlap, exclude=event.occurrence_id)),
            )
        )
    return Section(
        state="observed" if entries else "empty",
        freshness="unknown",
        observed_at=snapshot.observed_at,
        entries=tuple(entries),
        omissions={
            "cancelled": len(snapshot.events) - len(active),
            "entry_limit": max(0, len(active) - ENTRY_LIMIT),
        },
        origin="local_export" if snapshot.source_kind == "local-export" else "google_primary",
    )


async def email_section(
    service: EmailService, thread_id: str, *, origin: Literal["local_export", "gmail"]
) -> Section:
    thread = await service.read_thread(thread_id)
    entries = []
    for message in thread.messages[:ENTRY_LIMIT]:
        subject, subject_clipped = excerpt(message.subject, limit=64)
        body, body_clipped = excerpt(message.text, limit=TEXT_LIMIT - len(subject) - 3)
        entries.append(
            Entry(
                citation=f"email:{thread.id}/{message.id}",
                text=" | ".join(part for part in (subject, body) if part),
                excerpted=subject_clipped or body_clipped or message.truncated,
            )
        )
    return Section(
        state="observed",
        freshness="unknown",
        observed_at=datetime.now(UTC),
        entries=tuple(entries),
        omissions={"entry_limit": max(0, len(thread.messages) - ENTRY_LIMIT)},
        origin=origin,
    )


async def _read_source(source: Source, read: Reader | None) -> Section:
    if read is None:
        return Section(state="not_selected")
    try:
        async with asyncio.timeout(30 if source is Source.EMAIL else 5):
            return await read()
    except TimeoutError:
        return Section(state="timed_out")
    except CalendarError as exc:
        if exc.code == "calendar_provider_stale":
            return Section(state="stale")
        if exc.code == "calendar_timeout":
            return Section(state="timed_out")
        return Section(state="unavailable")
    except EmailError as exc:
        return Section(state="timed_out" if exc.code == "email_timeout" else "unavailable")
    except Exception:
        return Section(state="unavailable")


async def compose(day: date, zone: ZoneInfo, readers: Mapping[Source, Reader]) -> Briefing:
    window = day_window(day, zone)
    if readers.keys() & OPTIONAL:
        raise ValueError("Optional sources are outside the selected briefing scope.")
    sections = await asyncio.gather(
        *(_read_source(source, readers.get(source)) for source in Source)
    )
    return Briefing(
        day=day,
        timezone=zone.key,
        window=window,
        sections=dict(zip(Source, sections, strict=True)),
    )
