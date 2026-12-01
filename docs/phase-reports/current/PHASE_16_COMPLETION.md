# Phase 16 — Calendar and reminders

- Status: `complete`
- Started / updated: 2026-11-01 / 2026-11-30
- Namespace: current numbered roadmap
- Recommended Codex model / reasoning: gpt-6-astra / ultra (recommendation only)
- Prior implementation session start / five-hour stop: 2026-11-04 17:47 / 2026-11-04 22:47 America/Toronto

## Objective and scope

Inspect bounded events, detect conflicts, prepare unsent changes and reuse existing
owner-authored foreground reminder policy. Phase 7 dependency and independent Phase 15
acceptance are complete. Phase 16 requires zero email access. Read historical expansion J,
security, execution protocol, full roadmap and current architecture before implementation.
Local foundation used an explicit `.ics` source; owner now selected Google primary calendar.
No ambient account discovery, automatic provider acquisition, provider mutation, invitations,
background worker, client scopes or model tools. Live acquisition requires applicable approval.

## Baseline and preservation

Closeout resumed from clean `main` at `c1e0728`. The tracking ref and live `main` matched.
The closeout changes documentation only. The tested Calendar implementation and dependency locks
remain at the published source revision.

Baseline `fc0a54f`, branch `main`. Existing dirty provider/native/documentation changes
remain held, including shared architecture/security files. Snapshot exact bytes before edits.
Original initiation clock 2026-11-01 19:33, five-hour stop 2026-11-02 00:33 America/Toronto;
current resumption is recorded above and in the milestone log.
Reuse installed Python/ZoneInfo/tzdata, typed Core models, CLI and existing proactivity
store/preview/activation/disable/delete/foreground runner. No new scheduler or credential store.
Primary contracts checked: RFC 5545, Python ZoneInfo, Google Calendar event-list/auth docs.
Provider selection is missing information, not permission for account access.

## Acceptance checklist

- [x] Bounded local ICS read and provider-neutral validated snapshots; explicit observed-at,
  export freshness unknown, stale after five minutes, no persisted calendar copy.
- [x] UTC, IANA timezone, exclusive all-day ends, daily/weekly finite recurrence, DST gap/fold,
  exclusions, cancellation and half-open busy conflicts. Unsupported recurrence fails closed.
- [x] Source size <=256 KiB, <=100 source events, <=366 instances/series, <=512 returned
  occurrences, <=31-day query, <=5-second read deadline, zero retries/network/cost.
- [x] Reject invalid/duplicate/unsupported input, links/non-local files, malformed provider
  results; cancellation and disable/re-enable reject obsolete results. No automatic cache/retry.
- [x] Exact-source-bound changes are volatile proposals only; source text grants no authority.
  Reminders prepare existing zero-effect proactivity proposals; activation remains trusted-local.
- [x] Synthetic restart, duplicate/cancel/privacy/ownership tests and working/isolated full gates.
- [x] Setup, limits and recovery runbook. The owner approved the zero-cost setup and final
  Calendar-read, verified-email and OpenID scope set.
- [x] Protected Calendar grant created after explicit owner consent and exact verified email.
- [x] Authorized primary-calendar read and unsent proposal from one exact owner-approved window.
  Physical phone checks: **skipped by owner; unverified**.
- [x] Publish the four previously held documentation commits and verify local and remote refs.
- [x] Verify the final Phase 16 application source on GitHub CI and record the live proof.

## Milestone log

### Exact-window live acceptance and closeout — 2026-11-30

The owner approved one exact read window in the trusted-local dialog. The published `google-proof`
command used the existing protected Calendar grant and verified the selected account. The bounded
primary-calendar read and preparation both passed. The same volatile snapshot yielded conflict
evidence and one unsent local cancellation proposal. The receipt confirmed zero provider writes,
zero model/cloud calls, zero cost, no stored calendar snapshot and no approval for an event change.
Provider freshness and full availability remained unknown. The dialog captured only counts and
booleans in ignored local evidence. Account details, window endpoints and event data stay private.

The earlier receipt-framing failure stays in the history below. This attempt used the CLI output
fix published at `c1e0728`. That revision passed the Windows quality and secret-scan jobs in its
[exact GitHub workflow](https://github.com/DanCreates1/JARVIS/actions/runs/46559658335).

Fresh locked Windows verification on Python 3.12.16 passed **2,319 tests** with three existing
skips, one existing warning and **87.12%** combined statement/branch coverage against the 85%
floor. A rebuilt wheel matched all **221** package files and passed **205** installed Google
Calendar tests. Lock checks and sync, Ruff, Mypy, strict base/voice/vision/Garmin dependency
audits, Gitleaks, **175** PWA lifecycle/PCM tests, **72** desktop accessibility cases, **9**
`prototype-text` cases and **173** local links and anchors passed. The inactive `google-plan`
passed from source and the installed wheel. Application source, tests and locks match the
verified baseline. Local gate and aggregate proof receipts are kept under ignored `runtime/`.

### Google sign-in scope compatibility — 2026-11-30

The November 27 retry reached Google's token endpoint and returned `calendar_auth_scope_unexpected`.
No protected grant or event read resulted. The token's raw scopes and payload were discarded.
Google documents OpenID as part of its email sign-in flow. The updated CLI requests exactly
owned-event read, verified email and OpenID, and exposes the set before local confirmation. Auth
and renewal reject all other scopes, verify the exact account and discard any ID token. The
provider and protected credential binding use the same exact set. Existing bounds, primary-only
live proof and default-off runtime remain in force.

All **292** focused Calendar and reminder tests pass, including rejection of a missing OpenID
scope, extra profile permission and mismatched stored scope bindings. The synthetic full auth
and read proof ignores an ID token. A rebuilt wheel matches all **221** package files and passes
**204** installed Calendar tests. The full locked Windows suite on Python 3.12.14 passes with
**2,318 passed**, three skips, one existing warning and **87.11%** combined coverage. Ruff, Mypy,
base/optional/Garmin dependency audits, secret scan, 175 PWA lifecycle/PCM tests, 72 desktop
accessibility cases, nine `prototype-text` cases and 155 local links and anchors pass. No native
manifest, dependency lock or coverage threshold changed. Live proof remains pending.

Published `e2c08ef`. Branch, tracking and live remote agreed. The Windows quality and secret-scan
jobs passed in the [exact workflow](https://github.com/DanCreates1/JARVIS/actions/runs/46554308981).
The next live consent passed the exact scope check and reached Google user info. The existing
identity check emitted `calendar_account_mismatch`, which at that point also covered unverified or
malformed identity responses. No grant was stored and no Calendar event was read. Retained the
strict verification and split its failure codes. An ignored Windows dialog now captures the exact
read-window approval before opening consent and then runs the same gated CLI automatically.

The owner approved the updated permission set in the local dialog and completed Google consent.
The exact account verified and Windows Credential Manager created the protected Calendar grant.
Auth read zero events. The authorized proof attempt did not produce a usable local receipt because
the dialog could not parse the output following the confirmation prompt. The CLI now puts the
aggregate on its own line, with a piped-confirmation regression test. The dialog retains the
verified grant and requires one explicit read-window approval for the retry.

After the output fix, the locked Windows suite passed **2,319 tests**, with three existing skips,
one existing warning and **87.13%** combined coverage. Focused Calendar/reminder checks passed
**293** tests. The installed wheel matched **221** package files and passed **205** Calendar tests.
Root/Garmin lock checks, strict base/optional/Garmin audits, Ruff, Mypy, Gitleaks, 175 PWA
lifecycle/PCM tests, 72 desktop accessibility cases, nine prototype-text cases and 155 local links
and anchors passed. The pipe-framing check used a synthetic confirmation and no provider access.

### Closeout attempt and documentation publication — 2026-11-27

Owner approved GitHub sign-in through Git Credential Manager. Published the four previously
held documentation commits without rewriting their history. Local `main`, tracking `origin/main`
and live remote `main` agreed at `dc2f55e` after publication. The Windows quality and secret-scan
jobs passed in the [fresh workflow for that exact commit](https://github.com/DanCreates1/JARVIS/actions/runs/46029658041).

Retried the approved same-account Calendar consent with the existing Desktop client. Windows
application control blocked the generated CLI launcher. The supported `python -m jarvis` entry
point ran. One retry reported `calendar_auth_invalid`. Added fixed error codes for missing or
unexpected scopes and a missing refresh grant. The exact two-scope check and protected-store
requirements still apply. The next consent attempt timed out. No protected grant was created
and no event read or proposal was verified. The owner can approve the exact interval in the
local terminal after successful consent. The procedure retains no account, interval or token in
its diagnostic receipts.

Current focused Calendar and reminder suite passed **290 tests**, including fixed-code regressions.
An independently built wheel matched all **221** package files and passed **202** installed-wheel
Calendar adapter, authorization and proof tests. Lock checks, Ruff, Mypy, strict dependency audits,
Gitleaks and the PWA gates passed. Node reported **175** lifecycle/PCM, **72** desktop accessibility
and **9** `prototype-text` cases. Mypy ran using the universal wheel already pinned in `uv.lock`
after Windows blocked the native wheel. Windows also blocked the native coverage tracer. The first
Python 3.11 coverage run fell back to the Python tracer and failed in unrelated web fixtures and
the tracer itself. The same Python 3.11 source passed **2,316** functional tests with three existing
skips in 188.36 seconds, with coverage disabled for diagnosis. A separate isolated Python 3.12.14
environment installed from the hash-locked export passed **2,316** tests with three existing skips
and **87.11%** combined statement and branch coverage, above the unchanged 85% floor. The isolated
run used the Python tracer under the existing Windows application-control policy. Physical phone checks remain
**skipped by owner; unverified**.

### Google Calendar setup — 2026-11-27

Verified that the Google Calendar API is enabled in the selected Phase 15 project and that
the separate Calendar Desktop OAuth client was created. A browser inspection exposed the
first client's secret in tool output. The owner approved replacing that client. Removed it
and verified the existing Gmail client was still present. Created the replacement and
validated its private Desktop client JSON outside the checkout. The existing `google-auth`
command opened consent and returned `calendar_auth_timeout`. The protected grant and one
expressly approved exact read window remain acceptance prerequisites. No Calendar event read
or write is recorded at this milestone.

### Authorization reconciliation and release preflight — 2026-11-24

Resume baseline `5aac8a1`, clean `main`, two documentation commits ahead of tracking and live
`origin/main` at `ff28fe2`. The prior owner exchange approves the zero-cost Calendar API setup,
separate Desktop client, two requested scopes and the protected foreground-grant workflow.
The reply supplies neither endpoint of the proposed live read. The earlier setup session stopped
at Google sign-in. No project change, issued grant or live read is recorded. The no-prompt direction
was honored. The session used only public provider references and isolated synthetic verification.
No owner credentials, private Calendar data or connected Calendar credentials were accessed.

Fresh Windows Python 3.11.9 base suite: **2,315 passed**, three existing skips, **87.01%**
combined statement/branch coverage in 268.78 s. The existing Starlette warning remains.
The fresh installed wheel matches all **221** package files to the working source and passes
**201** Calendar adapter, protected-auth and proof tests. The inactive `google-plan` passes from
both installations. Root and Garmin locks and sync, Ruff format/lint, Mypy, strict base,
voice/vision and Garmin dependency audits, Gitleaks, **175** PWA lifecycle/PCM tests, **72**
desktop accessibility cases, **9** `prototype-text` cases and **155** local document links and
anchors passed. The PWA checks used Node 26.13.1. The local evidence is under ignored
`runtime/phase16-gates-20261124/`. The publication diff contains only documentation.

The noninteractive Git push preflight found no usable write credential. The GitHub connector can
read the repository, but `5aac8a1` is absent on GitHub and the connector lacks an exact local
commit upload operation. Preserve the existing commit history. Fresh GitHub CI for the local
work is pending publication.

### Independent Windows verification — 2026-11-23

Completed the work available under existing authority. On Windows with freshly synchronized
locked Python 3.11.9, the full suite passed **2,315 tests** with three existing skips and **86.99%**
combined statement/branch coverage in 235.52 s. The run used the CI-default coverage settings
and a fresh ignored `runtime/` temporary directory. The existing Starlette warning remains.

A diagnostic run with `COVERAGE_CORE=pytrace` reproduced web fixture failures and was stopped.
The 79-case contract, attachment and memory diagnostic and the full gate passed with the default
tracer. Application code, tests, coverage configuration and the 85% floor were unchanged.

Root and Garmin lock checks, Ruff, Mypy, strict base/optional/Garmin audits, Gitleaks, the
175 PWA lifecycle/PCM tests, 72 desktop accessibility cases, nine prototype desktop cases and
the inactive `google-plan` command passed. Verified local documentation links and anchors and
reviewed the publication diff. This milestone made zero live Google Calendar requests and
accessed zero owner credentials. Live acceptance remains pending. Physical phone checks remain
**skipped by owner; unverified**.

### Independent preflight — 2026-11-22

The owner directed that work without owner input come first. The master roadmap now records
the work order. Baseline `ff28fe2` matched `main`, `origin/main` and the live remote before this
documentation update. The Calendar runbook records that Google-side revocation can invalidate
Gmail credentials when both OAuth clients share the Phase 15 project.

- The inert `google-plan` and 289 focused Calendar/reminder tests passed on the prior review.
  A fresh wheel matches all 221 installed package files to source, prints the inactive plan,
  and passes 201 Google Calendar adapter, auth and proof tests in a locked Python 3.12 environment.
- Base, optional voice/vision and Garmin environments were synchronized and audited in separate
  ignored directories. Lock checks, strict audits, Ruff, Mypy, 175 PWA lifecycle/PCM tests,
  72 desktop accessibility cases, nine `prototype-text` cases, documentation anchors and secret
  scans passed.
- The full locked suite passed **2,315 tests** with three existing skips and **87.12%** combined
  statement/branch coverage in 367.36 s on Python 3.12.16 with pure-Python coverage. An earlier
  Python 3.11 full run reported fixture failures and was stopped. The focused 11-case attachment
  web diagnostic passed on 3.11. The complete 3.12 run used a fresh ignored temporary directory
  and retained the 85% coverage floor. The existing Starlette TestClient warning remains.
- Phase 16 has zero live Google access. The owner session still covers setup and new OAuth
  consent, Google sign-in, and a separately approved exact interval for one primary-calendar read.
  Publication and closure after that proof follow the existing gates.

### Protected foreground auth preparation — 2026-11-04

Resume baseline `57b0709`, `main`; all 32 held paths and installed package inventory frozen
under ignored `runtime/phase16/auth/`. First captured clock 17:47 America/Toronto; five-hour
stop 22:47. Setup, new grant and private live read remain unapproved. This milestone implements
inactive local entry points and synthetic verification only; it grants no external authority.

Frozen acceptance before measurement: exact account/client/primary/two-scope protected grant;
separate Windows Credential Manager namespace; volatile access tokens; create refuses replacement;
foreground renewal refuses scope expansion/refresh-token rotation; local deletion rechecked before
cached use and after renewal. Adapt the published reviewed Gmail PKCE/loopback/token transport and
protected-secret protocol without changing or importing held Gmail credentials. Callback bounded
to 180 seconds, eight requests/four active handlers, strict state/Host/path/issuer/body validation;
token and verified-email responses <=16 KiB with five-second deadlines, no redirects/retries/proxies.
Verify exact account before persistence. No event acquisition during login.

Initial proof validates whole-second <=7-day window before client/store access, configures <=100
entries, and makes one identity GET plus one event GET within the existing five-second deadline
including foreground renewal. Prepare one unsent cancellation from the volatile observed snapshot,
without reacquisition; empty calendar reports preparation unavailable honestly. Only counts/booleans
leave the command. Synthetic matrix must cover denial/default-off, hostile callbacks, malformed
client/token/store/identity, scope/account/calendar binding, restart/deletion/rotation/cancellation,
Windows synthetic-only storage, full auth/read/prepare composition and private-output exclusion.
Full working/isolated gates and exact publication are recorded below; live acceptance stays pending.

Implemented explicit `google-auth`, `google-disconnect` and `google-proof`; normal runtime and
service factory stay default-off. Calendar-owned auth adapts published reviewed Gmail protocol
code so no held Gmail source/store must be changed or imported. Distinct grant namespace and
primary/two-scope blob binding, bounded login/renewal, no replacement/rotation and pre-access
CLI confirmations pass the synthetic matrix. Login performs no event read. Proof reuses one
volatile observed snapshot for conflict counting and unsent preparation; empty inventory reports
read success with preparation unavailable rather than claiming full acceptance.

Final focused matrix **288 pass**, 20.69 s. Frozen working source **2,263 pass**, three existing
skips, **86.89%** combined statement/branch coverage, 274.71 s. Initial isolated source based on
`57b0709` also passes **2,261**, three skips, **86.85%**, 273.56 s, but is superseded for publication
by a new exact-source run after concurrent Gmail publication `3acf8a4`. That independent commit
contains four Gmail compatibility/setup/report paths; no Calendar source changed. Original held
snapshot has 30 byte/deletion-identical paths and two separately edited Gmail docs. All original
held paths stay outside this Calendar patch; no native/provider/configuration edit is swept in.
Current root package inventory is restored exactly after locked base sync/audit and optional-extra
sync/audit. No dependency or lock changes. Final isolated publication source based on `3acf8a4`:
**2,264 pass**, three existing skips, **86.85%** combined coverage, 237.57 s. Working/isolated
count difference belongs to preserved held source; no test, assertion or floor waived. Existing
Starlette TestClient deprecation retained. Final installed-wheel smoke, Ruff/Mypy/audit and
isolated PWA **175**, desktop **72**, prototype **9** gates pass again. Frozen Calendar code
unchanged; documentation alone updated after these suites.

Reviewed 14 safe paths, nine frozen code/test hashes, 150 local links/anchors and 618 exact source
files. Built/installed publication wheel matches frozen Calendar source. Actual Windows synthetic
auth/storage/renewal/read/prepare/deletion smoke passes: five mocked transport requests, exact
create refuses replacement, cached acquisition denies deleted grant, synthetic credential removed.
**Zero real Google requests**, owner credentials, provider mutations, model calls or spend.
Ruff format/lint/Mypy (187 source files), root optional/base and Garmin locks/sync/audits, PWA
lifecycle/PCM **175**, desktop **72**, prototype **9**, history/exact-source secret scans pass.

Development receipts: first focused run caught the obsolete `login_implemented=false` plan
assertion; updated it to implemented-but-inactive. Hash-required wheel dependency install initially
inherited an unpinned root constraint (`filelock>=4.2.1`); reinstalling the exact hash-pinned exported
lock with `uv --no-config pip install --require-hashes` succeeds, without modifying locks or package
versions. Initial prototype wrapper lost a PowerShell environment-variable assignment; file-backed
explicit environment rerun passes all nine prototype cases. Review intentionally rejected a moved
HEAD before staging; created a new isolated worktree at `3acf8a4`, preserving the old tested source.
Dependent missing-directory scan failures receive no pass credit; subsequent nonempty exact-source
scan passes. Initial isolated prototype helper also used a missing relative evidence-helper path;
absolute helper-path correction passes nine cases. Existing CRLF/LF checkout differences explain
raw non-task source byte differences; all 430 non-held source/test/script paths match after newline
normalization, and all nine task code/test hashes match exactly. No production assertion, coverage
threshold or security/approval boundary weakened.

### Google Calendar selection — 2026-11-01

Owner answered the pending source question: **Google Calendar**. This supersedes the missing
provider choice below; exact account/calendar target, new calendar OAuth grant and authorized
live read remain pending. No connected calendar or credential is inferred. Resume baseline
`1a1f7b6`; prior exact-commit CI passed. All 32 held paths and installed package inventory
snapshotted under ignored `runtime/phase16/google/`. First captured resume clock 20:18
America/Toronto; five-hour stop 01:18 on 2026-11-02.

Frozen independent milestone: inactive, default-off Google Calendar read adapter using a
trusted-host access-token port, consumed through existing CalendarService. Exact verified
account and explicit `primary`/owned-calendar selector; no calendar/account discovery, ambient
Gmail tokens, protected store/login creation or automatic auth fallback. Proposed narrow scopes
are `calendar.events.owned.readonly` plus `userinfo.email` for exact verified-account binding.
Shared/non-owned calendars remain unavailable under this contract. Target choice requested as
information; selecting Google does not approve a grant or private read. Owner subsequently
selected **primary calendar, same personal Google account as Phase 15**. Exact mailbox/client
file remain private local inputs; no account profile or credential discovery is needed to guess them.

Pre-measurement limits: one foreground five-second operation including token acquisition and
two GETs (verified-email identity <=16 KiB, one expanded event page <=1 MiB/512 entries), at most
31 days, zero retries/redirects/pagination/watch/sync/poll/write/model/cloud/cost. Return no partial
snapshot. Explicit unknown upstream freshness; stable exact-source revisions for prepare/re-read.
Test HTTP error/size/deadline/cancel/re-enable, malformed/duplicate JSON, account/scope mismatch,
ownership, recurrence instance/exception/cancellation, timezone/DST/all-day dates, overlap,
restart, stale proposal and absence of private diagnostic output before any live acceptance.
Prepare current scope/setup/retention/rollback review for later exact owner decision.

Implemented Google read port/service factory with default-off token acquisition and no production
auth source, client settings or startup activation. Account/calendar/scopes/expiry checked before
network; verified-email GET precedes event page. No arbitrary endpoint selection, proxies,
redirects, pagination, cookie reuse, compressed data or raw errors. Bounded factory can enforce
the proposed initial 100-entry proof ceiling. Service disable propagates to adapter generation,
preventing event GET after an obsolete identity response. `calendar google-plan` exposes the
concrete inert proposal; [setup review](../../GOOGLE_CALENDAR_SETUP.md) records authority/data limits.
Frozen Google/local/reminder focused matrix passes **171 tests**, 11.81 s before final formatting;
new Google subset contains 83 tests. Exact complete-source verification follows below.

Initial frozen Google milestone source passes **2,145 tests**, three existing skips,
**86.86%** combined statement/branch coverage, 264.13 s in working checkout. Isolated
publication source passes **2,143 tests**, three existing skips, **86.81%**, 258.56 s.
Existing Starlette TestClient deprecation retained; two-test difference belongs to held
working source. Ruff format/lint and Mypy pass (184 source files). Root optional/base and
Garmin locks/sync/audits pass, with no dependency/lock change; frozen root installed package
inventory unchanged. PWA lifecycle/PCM **175**, desktop **72**, prototype **9** pass.

Fresh exact publication wheel installed into the separate hash-locked environment passes
synthetic read/prepare/disable, 25-hour all-day DST interval and inactive plan CLI. Four
synthetic HTTP requests, **zero real Google requests**, owner credentials, provider writes,
model calls or cost. Five source hashes frozen before complete suites; documentation alone
updated afterward. Reviewed **10 safe paths**, all **32 held paths** preserved, **613** source
files and current local links/anchors; history/staged/exact-source secret scans and whitespace
checks pass. Current evidence is under ignored `runtime/phase16/google/` plus prefixed
`google-working`/`google-isolated`/PWA gate receipts in `runtime/phase16/`.

Development corrections: synthetic HTTP responses initially used an already-consumed mock
body; corrected to actual asynchronous byte streams without weakening production parsing.
Oversize fixture IDs were shortened to avoid Windows temp-path limits. An initial helper-copy
shell quoting error was corrected using a file-backed script; only the subsequent nonempty
staged/exact-source scans count. No production source changed after the final freeze.

Post-review bound correction supersedes the initial Google source receipt: conservative
whole-second rounding could otherwise widen a fractional 31-day query by one second. A shared
query-window validator now enforces the original 31-day ceiling **before token acquisition**;
invalid rounded windows make zero credential/provider calls. Initial live proof will require
whole-second endpoints and <=7 days. Frozen final v2 focused matrix: **172 pass**, 11.98 s.
Final exact isolated source: **2,144 pass**, three existing skips, **86.81%**, 257.13 s.
Final working source: **2,146 pass**, three existing skips, **86.86%**, 225.93 s.
Ruff format/lint/Mypy and rebuilt/installed exact-wheel synthetic smoke pass again; PWA,
dependency and lock source remain identical to their passing receipts above.

The first v2 working run had 2,145 passes plus one unrelated `WinError 5` during atomic replace
of a synthetic voice-settings fixture. No Calendar assertion failed. A fresh ignored absolute
basetemp passes all 18 voice diagnostics, then the complete working gate passes in a separate
new ignored directory. No voice source, assertion, permission policy, coverage floor or gate
was changed or skipped. Failed-run evidence remains retained and is not a full pass.
Final source hashes use `tested-source.json`; `tested-source-v1.json` preserves earlier hashes.
Final coverage logs are `google-working-v2-fresh` / `google-isolated-v2` and corresponding
`working-coverage-v2-fresh.json` / `isolated-coverage-v2.json`. Documentation updated only after
final tests. Prepared read/renewal approval remains pending; no auth or live activity occurred.

### Local foundation — prior verified work

1. Initiation: architecture/security/legacy references and current code/tools inspected.
   Calendar source selection requested; independent local adapter work continues.
2. Implemented used provider-neutral read contract, bounded local ICS adapter and explicit
   `calendar inspect`, `prepare` and `reminder` Core CLI entries. Calendar data stays volatile,
   outside models/PWA/cloud/memory. No source, store or credential discovery. No settings,
   scopes, migrations, dependency versions, production profiles or background controls changed.
3. Frozen synthetic oracle covers UTC/Toronto DST gap/fold, elapsed timed duration, exclusive
   all-day ends, finite daily/weekly recurrence, exclusions, cancelled/transparent conflicts,
   unsupported semantics, limits, malformed providers, actual five-second cancellation,
   disable/re-enable generations, file replacement/reparse/hardlink denial and private output.
   Actual reminder draft uses canonical store, exact activation, cross-host denial, restart,
   duplicate prevention, disable and deletion; zero effects/notification sends.
4. Review repaired ordinary-time reminder fold handling and clipped long all-day events to
   query windows before conflict comparison. Added regression for a 31-day event spanning
   fall-back (745 hours). Provider revalidation suppresses serializer diagnostics and maps
   error codes through a fixed allowlist; malformed provider data cannot disclose private
   values through warnings/errors. Focused final matrix: **88 tests pass**, 6.42 s before
   formatting-only allowlist normalization; both exact final-source full suites below include it.
5. Final exact frozen working source: **2,062 tests pass**, three existing skips, **86.75%**
   combined statement/branch coverage, 217.70 s. Exact isolated publication source:
   **2,060 tests pass**, three existing skips, **86.70%**, 204.38 s. Test-count difference
   belongs to preserved held working tests/provider source; none is swept into publication.
   Existing Starlette TestClient deprecation remains. Calendar module coverage:
   CLI/service 100%, parser 98.72%, models 97.70%, local-file adapter 91.36%.
6. Root/isolated Ruff format/lint and Mypy pass (183 source files). Locked root and Garmin
   sync/audits pass; root installed optional environment audit passes and its frozen package
   inventory remains unchanged. Working/isolated PWA lifecycle/PCM **175 tests**, desktop
   accessibility **72 cases**, prototype-text **9 cases** pass. No PWA source changed.
7. Fresh wheel built from exact publication source matches frozen module bytes. Installed into
   a separate hash-locked environment, it passes actual Windows synthetic read, prepare-cancel,
   new-service read, unchanged source and reminder-draft smoke. Zero owner credentials, network
   calendar reads, writes, model/cloud calls or cost. Synthetic file removed by harness.
8. Source review: **14 safe paths**, **140 local links/anchors**, **610 publication source files**,
   all **32 held paths** byte/deletion-identical. History, staged patch and exact publication
   source secret scans pass. Native manifests/provider edits/private/runtime artifacts excluded.

## Decisions, authority and blockers

Before live consent, no owner calendar, account, credential or provider profile was inspected. Local source
selection does not grant external calendar scopes or writes. Any provider-specific auth/read
needs the selected exact provider/account/calendar and applicable authority. New grants and
external writes remain consequential boundaries. Existing email approval covers email only.

Historical local-foundation blocker: source/provider question had no answer; no selected
owner `.ics` path or calendar provider/account/calendar/auth/read decision is available. No owner
source can be read or required live proof recorded without that input. Completed synthetic
implementation, recovery, release checks and prepared operator contract instead. Do not infer
Google selection from personal Gmail or inspect a connected calendar to guess. No Phase 17 work
started. Provider writes/invitations remain separately exact-approved future operations.
The later owner approval covers Google Calendar API setup, the separate Desktop client, the two
scopes, protected Windows refresh-grant storage and bounded foreground same-account renewal.
Google Cloud sign-in, API setup and client creation were verified. The owner later approved OpenID
sign-in and an exact initial read interval locally. Google consent and protected grant creation
passed. The [setup runbook](../../GOOGLE_CALENDAR_SETUP.md) preserves the one-page,
<=7-day/100-entry limit and the separate invocation boundary. Gmail approval
persists within its existing email scope. Protected Calendar login/storage/renewal and aggregate
proof are implemented for explicit trusted-local use and verified synthetically. Normal runtime
and bootstrap leave acquisition off. The successful exact-window proof above satisfies the
authorized read and unsent preparation gate.

## Verification and measurements

Frozen matrix and limits above precede implementation and measurement. Ignored evidence under
`runtime/phase16/`: held/source/package hash inventories, `final-working-v2` and
`final-isolated-v2` logs/exit receipts, coverage JSON, isolated worktree, built wheel and smoke.
Working Python 3.11.9; isolated/wheel Python 3.11.16; uv 0.12.15; Node 24.20.0;
Windows 10.0.26300; installed tzdata 2026.3. No provider performance measured.

Commands through RTK: `uv lock --check`, isolated `uv sync --locked --link-mode copy`,
Ruff format/check, `mypy src`, complete strict pytest with fresh absolute ignored runtime
basetemps and unchanged 85% coverage gate; root optional/base/Garmin `python -m pip_audit
--strict`; Garmin lock/sync; Node lifecycle/PCM and desktop/prototype harnesses;
`uv build --wheel`, hash-locked wheel installation and synthetic smoke; Gitleaks history/
staged/exact-source checks, link/anchor/source-hash review and `git diff --check`.

Development-only runs are superseded by final v2 source receipts. Initial wrapper had a
PowerShell exit-code escaping error after passing tests; two later superseded suites were
stopped for final privacy hardening. They earn no final-source gate credit. A Node receipt
printer initially failed on a Unicode checkmark after successful tests; UTF-8 output fixed
and Node gate rerun. Initial wheel setup hit Windows incompatible-hardlink error 396;
hash-locked `--link-mode copy` repair passes. Wheel smoke uses rebuilt publication wheel,
not the earlier working-source wheel. No source/gate/threshold weakened to pass.

## Known limits, recovery and deferred scope

Local export freshness cannot prove current provider state. Unsupported ICS semantics reject
the whole snapshot; conflict absence never proves availability across missing sources. No remote
PWA calendar scope, chat integration or notifications. Existing reminder controls remain off.
Google acquisition remains off in normal Core startup. The live receipt covers only the approved
primary-calendar invocation. Further private reads require applicable authority and any provider
write requires separate exact approval and scope. Protected Calendar access uses its separate
grant. [Setup and recovery](../../GOOGLE_CALENDAR_SETUP.md) documents scope, data minimization,
expiry and local disconnect. Physical phone checks remain **skipped by owner; unverified**.

## Publication and handoff

Local-foundation publication `1a1f7b6` passed exact-commit CI. Its task paths preserved all
32 held paths, including shared architecture/security and
email-resume changes. Ten application/test/ignore source hashes frozen before final full gates;
documentation alone updated afterward. Current architecture is unchanged; [calendar contract](../../CALENDAR.md)
records placement/lifecycle/recovery. Exact staged/publication agreement, root refs/push and
fresh exact-commit CI are separately checked during publication and retained in ignored receipt
plus final handoff. No phase completion or live provider acceptance inferred from publication.
The [master ledger](../../JARVIS_MASTER_ROADMAP.md#phase-ledger) records current progress.
Original Google read-adapter milestone published
ten reviewed paths; the 2026-11-04 protected-auth milestone contains 14 reviewed paths. Source
hashes, exact tested/publication tree, refs and fresh CI are separately retained in ignored
`runtime/phase16/auth/` receipts and final handoff. No live/provider/phase completion inferred.

The final application source at `c1e0728` passed exact GitHub CI. This receipt and the current
roadmap, overview, architecture and setup updates document the verified closeout. The earlier four
documentation commits were published at `dc2f55e`.

The primary roadmap has 17 of 19 receipts closed (about 89%). **Initiate Phase 18 — Daily briefing**
when requested. Phases 10, 15, 16 and 17 satisfy its required dependencies. The successful Calendar
proof authorized one window. Any fresh Calendar read in a briefing needs applicable authority.
[Current work order](../../JARVIS_MASTER_ROADMAP.md#next-action).
