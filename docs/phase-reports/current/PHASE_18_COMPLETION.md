# Phase 18 — Daily briefing

- Status: `complete`
- Started / updated: 2026-11-30 / 2026-12-03
- Namespace: current numbered roadmap
- Recommended Codex model / reasoning: `gpt-6-astra` / `xhigh`, `ultra` for authority decisions
- Last verified milestone: live public-source briefing, release gates and exact-source CI

## Objective and scope

Compose a concise attributed briefing from exact owner-selected calendar, email, memory,
task/project and reminder evidence. Reuse Phase 17 for an optional local inbox cue. The trusted
laptop terminal is the first presentation surface and the only selected output destination.
Garmin, weather and news are optional and omitted from this release. Phases 10, 15, 16 and 17
are complete. Historical expansion M supplied the composition idea. Phase 18 adds no new
permissions, persistent briefing store, external delivery, or background source acquisition.

## Baseline and preservation

- Clean `main` at `c20b467`, tracking `origin/main`. No package or lock change planned.
- Reuse typed email/calendar ports, canonical owner-partitioned SQLite stores and the generic
  Phase 17 local inbox. Prototype and native publication rules apply.
- Windows has Python 3.11.9 and 3.12.16, Node 26.13.1 and uv 0.12.5. RTK 1.2.1 and Gitleaks
  8.30.1 are available via the existing Phase 16 gate tools. The baseline root environment
  has no optional voice/vision packages, which were installed and audited separately.

## Acceptance checklist

Frozen before implementation and fixture evaluation:

- [x] Bounded calendar local-day selection (including 23/25-hour days), chronological events,
  half-open busy conflicts, and explicit omission of cancelled events. Fixed source fixtures
  plus source-specific empty, unselected, stale, conflict, timeout and unavailable behavior.
- [x] One explicit calendar source and one exact email thread per run, up to three exact IDs
  each for memory, tasks/projects and reminders. At most four entries per section, 160 source
  text characters per entry, and no retry. Calendar/local-state deadlines 5 s and email 30 s.
- [x] Exact source attribution and honest freshness. Stale calendar/invalid evidence and
  contradictory or expired memory contribute no facts. Unknown provider/export freshness is
  visible. Zero guessed action, availability, event, or deadline. Zero model calls/cost,
  actions, provider writes, sends, private persistence or remote-client scopes.
- [x] Ownership, malformed content, terminal escapes, cancellation, missing store, repeat and
  restart. Exact scheduled cue uses the existing local inbox and current policy, with zero
  source acquisition before admission and no effect on its lifecycle.
- [x] Bounded live configured-source demonstration with a public export after synthetic
  checks. Physical phone checks **skipped by owner; unverified**.
- [x] Current setup/recovery and local quality, privacy, audit and secret gates.
- [x] Reviewed publication and fresh exact-source CI after live verification.

## Milestone log

- Read current execution, roadmap, architecture, historical expansion and applicable source
  receipts. Prior Gmail and Calendar approvals were for exact Phase 15/16 reads. No private
  stores or provider sources read during baseline inspection.
- Implemented deterministic local composition with typed source projections, explicit selection,
  counts-only output and an existing Phase 17 cue. Read-only Core snapshots avoid initialization,
  repair and migrations. Added the [briefing runbook](../../DAILY_BRIEFING.md).
- Passed 11 synthetic checks including actual local ICS/EML adapters, SQLite owner boundaries,
  approved memory versus conflicts/expiry/quarantine, project status counts, reminder and scheduled
  candidate lifecycle, provider approval boundary, cancellation and display escaping.
- Resumed on `c46f06b` with the unpublished briefing changes present. The existing release
  gate binaries supplied Gitleaks 8.30.1. Windows Application Control denied RTK, so the
  allowed gate programs ran directly. The public calendar export returned HTTP 200 and the
  original briefing reported it unavailable. Its `METHOD:PUBLISH` header was outside the
  existing ICS allowlist. The narrow repair admits that value as read-only evidence and
  keeps other methods, duplicate declarations and parameterized methods fail-closed.
- The shell, JSON and counts-only entry points passed against the unmodified public source.
  The result included one attributed all-day event matching the publisher's date and title,
  no conflict, unknown source freshness, seven unselected sections and $0 cost. The downloaded
  export contained 75 events and its SHA-256 stayed
  `9942c5c5acbf1de367aef289a8a2d8de838caab355413b2de3bfbc62bfe7d2da` across reads.

## Decisions and authority

- A generic inbox suggestion can identify when the owner may request a briefing. Source
  selection stays with the invoking owner. Production worker activation stays out of scope.
- Use the public GOV.UK England and Wales calendar export for the briefing command's explicit
  local ICS path. The public choice
  needs no account, credentials, private store or provider scope. The live oracle is December
  25, 2026 in `Europe/London`, one attributed all-day `Christmas Day` event covering local
  midnight to midnight, unknown export freshness, zero conflicts, all other sections explicitly
  unselected, and $0 cost. Compare against the publisher's listing and keep the original source
  bytes in ignored runtime storage. Protected provider and private owner-source reads retain
  their existing approval requirements. [Publisher listing](https://www.gov.uk/bank-holidays),
  [ICS export](https://www.gov.uk/bank-holidays/england-and-wales.ics).

## Verification and measurements

Focused briefing suite **11 passed**. Ruff and mypy passed. Both locks and locked sync passed.
Root, Garmin and separately installed voice/vision dependency audits reported zero known
vulnerabilities. Node lifecycle **175 passed**, desktop accessibility **72 passed**, prototype
desktop **9 passed**. Local history/source secret scans passed.

- Working locked suite on Python 3.11.9: **2,330 passed**, three existing skips, one warning,
  **86.99%** combined statement and branch coverage against the unchanged 85% floor.
- A wheel built from the reviewed source and installed into a separate hash-locked Windows
  environment matches **224** packaged source files. Its actual CLI reads only the selected
  synthetic ICS and EML exports, with four visible calendar entries, two marked conflicts, one
  email entry, explicit omissions, and zero cost.
- Isolated Python 3.12.16 Ruff and mypy with Python 3.12 targeting passed. The initial isolated
  mypy run used the default 3.11 target with a 3.12-only NumPy stub and stopped at its syntax.
  The standard 3.11 mypy gate already passed in the working checkout. Isolated pytest passed
  **2,330 tests**, with three existing skips, one warning, and **87.08%** coverage in 260.67 s.
- Primary contracts checked for elapsed deadlines, local SQLite snapshots and protected provider
  read boundaries. [Python asyncio](https://docs.python.org/3.11/library/asyncio-task.html),
  [SQLite URI modes](https://sqlite.org/uri.html),
  [Google Calendar event list](https://developers.google.com/workspace/calendar/api/v3/reference/events/list),
  [Gmail thread get](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.threads/get).

2026-12-03 refresh: **104** focused Calendar, reminders and briefing tests passed, including five
published-header regressions. Root/Garmin locks and locked sync, Ruff format/lint, mypy for 194
source files, strict base/voice/vision/Garmin audits and Gitleaks history and clean-source scans
passed. Desktop regression gates passed in the working and isolated source with **175** lifecycle/PCM
tests, **72** accessibility checks and **9** prototype checks.

- Working locked suite on Python 3.11.9: **2,335 passed**, three existing skips, one existing
  warning, **86.96%** combined coverage against the unchanged 85% floor in 252.75 s.
- Isolated locked suite on Python 3.11.9: **2,335 passed**, three existing skips, one existing
  warning, **86.96%** combined coverage in 250.11 s. Both suites passed the same test and coverage
  gates. The isolated root and Garmin strict audits, Ruff and mypy also passed.
- The rebuilt wheel was installed into a separate environment with hash-locked dependencies.
  All **224** installed package files matched the reviewed source and wheel bytes. The installed
  CLI returned the same public exact-day evidence counts as the working source.
- The first archive directory scan overlapped independent Garmin/PWA preparation and reported
  findings in the mixed scan target. A fresh extraction of the reviewed tree with no generated
  dependencies or browser data passed the Gitleaks source scan with zero findings. Git history
  also passed. The isolated pytest preflight initially used the wrong ignore-rule spelling;
  it resumed with a new workspace-local ignored directory and the unchanged pytest thresholds.

The live check used the original export in ignored `runtime/` and ran the following command in
terminal, `--json` and `--counts-only` modes.

```powershell
uv run --locked python -m jarvis briefing show --timezone Europe/London --day 2026-12-25 `
  --calendar <absolute-path-to-england-and-wales.ics>
```

## Known limits, recovery and deferred scope

The laptop must be available. The live check covered a public calendar export. The protected
provider and private Core paths were exercised with synthetic evidence for this phase. Export
freshness remains unknown. See the [briefing runbook](../../DAILY_BRIEFING.md) for source selection,
omissions and recovery. Manual phone checks are **skipped by owner; unverified**.

## Publication and handoff

The original session verified HEAD, tracking and live remote at `c20b467`. The closeout session
verified all three at `c46f06b` before reviewing the unpublished Phase 18 changes. Reviewed source,
tests and documentation were published as `0d324c7aa0fe45db197994c971d7b8154feb23ea`. Local HEAD,
tracking and live `main` matched. The Windows quality and secret scan jobs passed in the fresh
[source CI run](https://github.com/DanCreates1/JARVIS/actions/runs/47204418148).

The documentation closeout records this evidence without changing the verified application,
tests, dependencies, or configuration. Its own refs and fresh CI are verified independently
and recorded in the local release receipts and final handoff. Evidence and public feed bytes
stay in ignored `runtime/`. Native dependency publication remains held.

Progress is **18 of 19 primary phase receipts closed (~95%)**, counted without weights. The next
delivery phase is [Phase 19 — Laptop/PWA release and operations](../../JARVIS_MASTER_ROADMAP.md#phase-19--laptoppwa-release-and-operations),
when requested.
