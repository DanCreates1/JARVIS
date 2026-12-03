"""Trusted-laptop entry point for a volatile daily briefing."""

from __future__ import annotations

import asyncio
import json
import sys
from datetime import date, datetime
from functools import partial
from pathlib import Path
from typing import Annotated
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import typer

from jarvis.briefing import (
    Briefing,
    Reader,
    Section,
    Source,
    calendar_section,
    compose,
    day_window,
    email_section,
)
from jarvis.briefing_sources import LocalBriefingSources, Selection
from jarvis.calendar.local import LocalCalendar
from jarvis.calendar.models import CalendarWindow
from jarvis.calendar.service import CalendarService
from jarvis.config import Settings
from jarvis.email.exports import LocalEmailExports
from jarvis.email.models import validate_id
from jarvis.email.service import EmailService
from jarvis.memory.identity import local_memory_host_id
from jarvis.proactivity.policy import HostProactivityPolicy

app = typer.Typer(no_args_is_help=True, help="Read a daily briefing in the trusted local terminal.")


def _interactive() -> bool:
    return sys.stdin.isatty() and sys.stdout.isatty()


def _display(briefing: Briefing) -> str:
    lines = [f"Daily briefing for {briefing.day.isoformat()} ({briefing.timezone})"]
    for source, section in briefing.sections.items():
        title = source.value.replace("_", " ").capitalize()
        state = section.state.replace("_", " ")
        freshness = " (source freshness unknown)" if section.freshness == "unknown" else ""
        lines.append(f"\n{title} — {state}{freshness}")
        for entry in section.entries:
            time_label = ""
            if entry.starts_at is not None:
                time_label = entry.starts_at.isoformat(timespec="minutes") + " "
            if entry.ends_at is not None:
                time_label += f"to {entry.ends_at.isoformat(timespec='minutes')} "
            indicators = [entry.status] if entry.status else []
            if entry.all_day:
                indicators.append("all day")
            if entry.busy_conflict:
                indicators.append("overlaps another busy event")
            if entry.excerpted:
                indicators.append("excerpt")
            if entry.supplied_checklist:
                counts = ", ".join(
                    f"{count} {status}" for status, count in entry.supplied_checklist.items()
                )
                indicators.append(f"supplied checklist {counts}")
            annotation = f" ({', '.join(indicators)})" if indicators else ""
            text = json.dumps(entry.text, ensure_ascii=True)
            citation = json.dumps(entry.citation, ensure_ascii=True)
            lines.append(f"- {time_label}{text}{annotation} [{citation}]")
        if omitted := [
            f"{count} {reason.replace('_', ' ')}"
            for reason, count in (section.omissions or {}).items()
            if count
        ]:
            lines.append(f"  Omitted {', '.join(omitted)}.")
    return "\n".join(lines)


async def _local_calendar(path: Path, window: CalendarWindow, zone: ZoneInfo) -> Section:
    provider = LocalCalendar(path, timezone=zone.key)
    service = CalendarService(provider, source_id=provider.source_id, enabled=True)
    return await calendar_section(service, window, zone)


async def _google_calendar(
    account: str, client_file: Path, window: CalendarWindow, zone: ZoneInfo
) -> Section:
    from jarvis.calendar.google import build_google_calendar_service
    from jarvis.calendar.google_auth import ProtectedGoogleCalendarTokenSource, load_desktop_client
    from jarvis.calendar.google_credentials import WindowsGoogleCalendarCredentials

    client = load_desktop_client(client_file)
    service = build_google_calendar_service(
        account,
        ProtectedGoogleCalendarTokenSource(
            account, client, WindowsGoogleCalendarCredentials(account, client.client_id)
        ),
        enabled=True,
        max_events=100,
    )
    try:
        return await calendar_section(service, window, zone)
    finally:
        service.enabled = False


async def _local_email(root: Path, thread: str) -> Section:
    return await email_section(EmailService(LocalEmailExports(root)), thread, origin="local_export")


async def _gmail(account: str, client_file: Path, thread: str) -> Section:
    from jarvis.email.gmail import GmailReadProvider
    from jarvis.email.gmail_auth import ProtectedGmailTokenSource, load_desktop_client
    from jarvis.email.gmail_credentials import WindowsGmailCredentials

    client = load_desktop_client(client_file)
    provider = GmailReadProvider(
        account,
        ProtectedGmailTokenSource(
            account, client, WindowsGmailCredentials(account, client.client_id)
        ),
        enabled=True,
        max_messages=3,
    )
    service = EmailService(provider, source_kind="provider")
    try:
        return await email_section(service, provider.canonical_id(thread, kind="t"), origin="gmail")
    finally:
        service.enabled = False
        provider.enabled = False


def _local_sources() -> LocalBriefingSources:
    settings = Settings()
    return LocalBriefingSources(
        settings.database_path,
        host=local_memory_host_id(),
        policy=HostProactivityPolicy(
            enabled=settings.proactivity_enabled,
            enabled_features=frozenset(settings.proactivity_enabled_features),
        ),
        runner_enabled=settings.proactivity_runner_enabled,
    )


async def _run(
    day: date,
    zone: ZoneInfo,
    readers: dict[Source, Reader],
    local: LocalBriefingSources | None,
    cue: str | None,
) -> Briefing:
    if cue is not None and (local is None or not await local.schedule_allows(cue)):
        raise ValueError("Scheduled briefing cue is unavailable.")
    briefing = await compose(day, zone, readers)
    if cue is not None and (local is None or not await local.schedule_allows(cue)):
        raise ValueError("Scheduled briefing cue is unavailable.")
    return briefing


@app.command("show")
def show(
    timezone: Annotated[str, typer.Option(help="IANA timezone for the briefing day.")],
    day: Annotated[
        str | None, typer.Option(help="ISO date. Defaults to today in the timezone.")
    ] = None,
    calendar: Annotated[Path | None, typer.Option(help="One absolute local ICS file.")] = None,
    email_root: Annotated[
        Path | None, typer.Option(help="Absolute local email export root.")
    ] = None,
    email_thread: Annotated[str | None, typer.Option(help="Exact local export thread ID.")] = None,
    google_calendar: Annotated[
        bool, typer.Option(help="Select the protected Google primary calendar.")
    ] = False,
    gmail_thread: Annotated[
        str | None, typer.Option(help="Select one exact protected Gmail thread.")
    ] = None,
    google_account: Annotated[
        str | None, typer.Option(help="Exact account for selected Google sources.")
    ] = None,
    google_client_file: Annotated[
        Path | None, typer.Option(help="Matching local Desktop OAuth client JSON.")
    ] = None,
    memory_id: Annotated[
        list[str] | None, typer.Option(help="Exact committed memory ID, up to three.")
    ] = None,
    task_id: Annotated[
        list[str] | None, typer.Option(help="Exact task or project review task ID, up to three.")
    ] = None,
    reminder_candidate: Annotated[
        list[str] | None, typer.Option(help="Exact local reminder candidate, up to three.")
    ] = None,
    scheduled_candidate: Annotated[
        str | None, typer.Option(help="Require an active local daily briefing cue.")
    ] = None,
    counts_only: Annotated[
        bool, typer.Option(help="Print section counts without evidence content or IDs.")
    ] = False,
    json_output: Annotated[bool, typer.Option("--json", help="Print structured evidence.")] = False,
) -> None:
    """Show source excerpts, freshness and omissions without calling a model."""
    try:
        zone = ZoneInfo(timezone)
        local_day = date.fromisoformat(day) if day is not None else datetime.now(zone).date()
        window = day_window(local_day, zone)
        selection = Selection(
            memory=tuple(memory_id or ()),
            tasks=tuple(task_id or ()),
            reminders=tuple(reminder_candidate or ()),
            scheduled_candidate=scheduled_candidate,
        )
        if counts_only and json_output:
            raise ValueError("Choose one output format.")
        if (email_root is None) != (email_thread is None):
            raise ValueError("Local email selection requires both root and thread.")
        if (calendar is not None and google_calendar) or (
            email_thread is not None and gmail_thread is not None
        ):
            raise ValueError("Choose one source per section.")
        live = google_calendar or gmail_thread is not None
        if live != (google_account is not None and google_client_file is not None) or (
            not live and (google_account is not None or google_client_file is not None)
        ):
            raise ValueError("Protected sources require exact account and client file.")
        readers: dict[Source, Reader] = {}
        if calendar is not None:
            readers[Source.CALENDAR] = partial(_local_calendar, calendar, window, zone)
        if email_root is not None and email_thread is not None:
            readers[Source.EMAIL] = partial(_local_email, email_root, validate_id(email_thread))
        if google_account is not None and google_client_file is not None:
            if google_calendar:
                from jarvis.calendar.google import _account

                readers[Source.CALENDAR] = partial(
                    _google_calendar, _account(google_account), google_client_file, window, zone
                )
            if gmail_thread is not None:
                from jarvis.email.gmail import _account as gmail_account
                from jarvis.email.gmail import _provider_id

                readers[Source.EMAIL] = partial(
                    _gmail,
                    gmail_account(google_account),
                    google_client_file,
                    _provider_id(gmail_thread),
                )
        local = None
        if (
            selection.memory
            or selection.tasks
            or selection.reminders
            or selection.scheduled_candidate
        ):
            local = _local_sources()
            if selection.memory:
                readers[Source.MEMORY] = partial(local.memory, selection)
            if selection.tasks:
                readers[Source.TASKS] = partial(local.tasks, selection)
            if selection.reminders:
                readers[Source.REMINDERS] = partial(local.reminders, selection, window)
        if live:
            if not _interactive():
                raise ValueError("Protected reads require an interactive terminal.")
            if google_calendar:
                typer.echo(
                    f"Google primary calendar, {window.start.isoformat()} to "
                    f"{window.end.isoformat()}, up to 100 events."
                )
            if gmail_thread is not None:
                typer.echo("One selected Gmail thread, up to three messages of 128 KiB each.")
            if not typer.confirm(
                "Read the exact selected Google sources now using existing protected grants?",
                default=False,
            ):
                raise typer.Exit(0)
    except (ValueError, ZoneInfoNotFoundError, OverflowError):
        typer.echo("Invalid briefing selection or interactive approval unavailable.", err=True)
        raise typer.Exit(2) from None

    try:
        result = asyncio.run(_run(local_day, zone, readers, local, selection.scheduled_candidate))
    except Exception:
        typer.echo("Briefing unavailable.", err=True)
        raise typer.Exit(1) from None
    # Escape source text in every presentation so it cannot insert terminal control characters.
    if counts_only:
        typer.echo(json.dumps(result.counts(), ensure_ascii=True))
    elif json_output:
        typer.echo(json.dumps(result.model_dump(mode="json", exclude_none=True), ensure_ascii=True))
    else:
        typer.echo(_display(result))
