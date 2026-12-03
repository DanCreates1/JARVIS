# Daily briefing

The trusted laptop terminal shows one local-day briefing from sources you name. It quotes bounded
source text, gives a reference for each entry, and shows why selected evidence is missing. It also
reports which sections you left unselected. The command requires no running model.

```powershell
rtk proxy uv run --locked jarvis briefing show --timezone America/Toronto `
  --calendar <absolute-path-to-export.ics> `
  --email-root <absolute-path-to-export-root> --email-thread <exact-thread-id> `
  --memory-id <exact-memory-id> --task-id <exact-task-id>
```

Each source option is independent. With no source options the briefing shows the day and unselected
sections. Today is resolved in the requested IANA timezone. Use `--day YYYY-MM-DD` to choose another
day. The calendar interval runs from local midnight to the following local midnight, including
23- and 25-hour days. `--json` returns structured evidence. `--counts-only` returns section
statuses, counts and omission reasons without evidence text, private record IDs or source
locations. Keep the detailed result on the trusted laptop.

| Source | Selection and evidence |
| --- | --- |
| Calendar | One explicit local ICS or protected Google primary calendar. Shows up to four chronological occurrences. Busy overlap uses the full observed window and half-open intervals. Cancelled entries and display limits are reported. Calendar availability outside the selected source is unknown. |
| Email | One exact local export thread or protected Gmail thread. Shows subject and quoted text from up to four messages with message references. Dates and suggested actions remain quoted evidence. |
| Memory | Up to three exact IDs from the current local owner's Core store. Includes committed, unexpired, non-derived items without open conflicts. Corrected and deleted records, unapproved candidates and other owners' IDs are unavailable. |
| Tasks and projects | Up to three exact task IDs from the current local owner's Core store. Shows durable objective and status. An owner-supplied project review includes checklist status counts. |
| Reminders | Up to three exact ready local inbox candidate IDs for owner-authored Calendar reminders. Requires current proactivity and runner opt-in and a notice available on the requested day. |

An observation time is when Core read the source. Export and provider freshness remain unknown.
An old calendar observation is withheld. Empty, unselected, stale, timed out, and unavailable
are distinct. Source text is limited to 160 characters per entry and is escaped for terminal
display. Garmin, weather and news are outside this release's configured sources.

## Protected Google sources

Use `--google-calendar` for the exact primary-calendar day or `--gmail-thread <exact-thread-id>`
for one Gmail thread. Supply the matching `--google-account` and `--google-client-file`. The
command presents a trusted interactive confirmation before opening a selected provider. Each
operation uses its own existing Windows Credential Manager grant and can renew access in the
foreground. Calendar is bounded to 100 events. Gmail is bounded to three messages of at most
128 KiB each. See [Calendar setup](GOOGLE_CALENDAR_SETUP.md) and [Gmail setup](GMAIL_SETUP.md).

A missing or invalid grant becomes an unavailable source. Declining approval ends the command
before acquisition. Cancel with Ctrl+C. A later invocation uses a fresh source read and any
required confirmation. Each calendar or local-state read has a five-second deadline. Email has a
30-second deadline. Reads are concurrent across sections, with no briefing retries.

## Timing and recovery

Run on demand, or use `--scheduled-candidate <id>` with an existing active, locally owned
`daily.briefing` inbox item from [bounded proactivity](BACKGROUND_PROACTIVITY.md). Current global,
feature, runner, availability, expiry, owner and quiet-hour checks must pass before acquisition
and again before display. Set the time and any recurrence in the existing approved rule. The
rule produces a generic local cue. Open the briefing yourself with explicit source selections.
The cue is read-only and can be dismissed through the existing inbox controls.

The briefing uses read-only snapshots of existing canonical SQLite state. It has no migration,
application writes, own cache, retained briefing, model context, client API, scope, provider write
or sender. Each section reports its own observation time because sources can change independently.
Repeat the command after fixing an unavailable source. Remove or dismiss a cue using the normal
proactivity instructions. The laptop must be available for Core-backed work.
