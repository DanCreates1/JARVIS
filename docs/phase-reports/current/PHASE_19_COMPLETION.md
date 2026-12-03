# Phase 19 — Laptop/PWA release and operations

- Status: `complete`
- Started / updated: 2026-12-03 / 2026-12-03
- Namespace: current numbered roadmap
- Recommended Codex model / reasoning: `gpt-6-astra` / `xhigh`, `ultra` for authority decisions
- Last verified milestone: working and isolated Windows release gates, recovery, enforced soak and exact-source CI

## Objective and scope

Verify the Windows laptop and PWA release across the existing profiles and trusted-local workflows.
Reuse the Core, startup and diagnostic entry points, authenticated browser transport, SQLite
migrations, encrypted recovery tooling and the existing release gates. Phases 7–18 are complete.
Use disposable synthetic state. Signing, public deployment, native distribution, production
activation and owner-store replacement are excluded.

## Baseline and preservation

- Clean `main` at `f84e702968bcbdee74752b3e8bbd4bfa3a51a5e6`, matching tracking and live GitHub.
- uv 0.12.5, Node 26.13.1, Gitleaks 8.30.1 and Ollama 0.40.19 available. Windows Application
  Control blocks the available RTK binary. Use allowed gate programs directly under the same
  lock, tests and audit rules. Ollama lists `qwen:latest` but lacks the required `qwen3:1.7b`.
- Native dependency publication remains held. Historical provider and endpoint limits carry over.

## Acceptance checklist

Targets and fixtures selected before measurement:

- [x] Integrated feature matrix across Phases 7–18 using current source. Use real authenticated
  `prototype-text` and `daily-text` PWA/Core/Ollama, the fixed text corpus and profile-specific
  tests for Garmin, files, memory, research, speech, Windows controls, tasks, email, calendar,
  worker and briefing. Preserve exact scope, privacy, failure and $0 boundaries. Recheck public
  evidence availability and carry forward the exact limits of protected-provider and effect receipts.
- [x] Real synthetic restart/reconnect/erasure and immutable retry/cancel. Inherit the prototype
  ten-turn warm thresholds, median first text ≤3 s, p95 ≤8 s and completion p95 ≤30 s, plus
  cancellation within 5 s with zero late visible additions. Cold progress/error within 1 s and
  response or actionable unavailable state within 60 s, recorded separately. Apply the
  unchanged corpus rubrics. Prototype requires ≥8/10 with A1/U1. Daily text requires two complete
  runs with 10/10 original, ≥36/40 additional and T33–T40 all passing in each.
- [x] Desktop accessibility passes every existing standard and `prototype-text` harness case.
  Transport benchmark uses 100 reconnects and 10,000 events, p95 ≤25 ms, RSS growth ≤50 MiB,
  shell ≤256,000 bytes and zero replay/ownership/cache exposure failures. These are desktop or
  synthetic measurements. Manual and physical phone checks **skipped by owner; unverified**.
- [x] Legacy encrypted-recovery benchmark delivers 100 full backup/restore/shadow/cutover/rollback
  cycles, 100 rejected corruptions and one 64 MiB payload. Targets are backup/restore p95 ≤2,000 ms,
  shadow p95 ≤1,000 ms, transition p95 ≤100 ms, RSS growth ≤100 MiB and zero false accepts or drift.
- [x] Existing Phase 17 worker simulation and enforced soak complete ≥1,800 ticks/seconds, three
  expected inbox entries, p95 ≤50 ms, CPU ≤5% of one core and RSS growth ≤50 MiB. Zero provider,
  tool, task, effect, send, spend or private-preview activity. Use only the fixture worker.
- [x] Windows operations guidance covers diagnostics, one writer, outages, reconnect/erase,
  encrypted restore and rollback, retention, optional integrations and maintenance.
- [x] Current working and clean-source gates, strict locked base/optional/sidecar audits, history
  and source secret scans and the 85% coverage floor.
- [x] Reviewed publication, exact ref agreement and fresh Windows CI.

## Milestone log

- Read the current execution/roadmap/architecture, prototype recovery, encrypted migration,
  Windows setup and historical PWA evidence. Identified existing acceptance programs and release
  tools. No private dataset or protected integration was accessed during preflight.
- Explicit free setup restored only the documented pinned Ollama model `qwen3:1.7b`, digest
  `8f68893c685c…`. The existing alternate model stayed present. The acceptance scripts still
  require an already installed model, and all weights remain outside Git.
- Node passed 175 lifecycle/worklet tests and Edge passed 72 standard plus nine prototype
  accessibility checks. Synthetic transport passed 100 reconnects and 10,000 events, p95
  0.2157 ms, RSS growth 0.711 MiB and shell 137,987 bytes, with zero duplicates, gaps,
  cross-session deliveries, offline effects or retained private state after cleanup.
- Confirmed encrypted backup's late destination conflict could delete another writer's file.
  Cleanup now requires this invocation's exclusive open. The local SQLite snapshot also checks
  foreign keys and closes both handles before cleanup. The focused recovery suite passed 23 tests.
- Rehearsed the module CLI on synthetic state from the authenticated browser fixture. The local
  and encrypted backup paths produced the same logical snapshot. An authenticated restore to a
  fresh directory passed integrity, foreign keys and shadow comparison. A duplicate restore
  refused the existing destination and preserved its bytes. Doctor and a foreground loopback
  start served the prototype shell with CSP in 10.38 seconds for the complete rehearsal.
- The public research browser harness failed on a source with one supplementary Unicode character
  before an excerpt. Both original Core citations matched the exact Python code-point spans.
  Updated the desktop harness to verify those same code-point spans in JavaScript. Live rerun
  passed four groups including two real public-source acquisitions, blocked discovery fallback,
  immutable replay, restart freshness and erase. No model calls, storage or spend.
- The public calendar export still matches the accepted SHA-256 and returned one attributed
  Christmas Day entry with no conflict, unknown export freshness and seven unselected sections.
  The preliminary relative-path invocation returned unavailable. The documented absolute path
  passed both JSON and counts-only modes with $0 cost. [Publisher listing](https://www.gov.uk/bank-holidays),
  [public ICS export](https://www.gov.uk/bank-holidays/england-and-wales.ics).
- Live file and memory harnesses passed six and seven groups respectively, with three file-grounded
  replies, one approved-memory reply, no automatic memory capture and no residual memory/FTS/
  provenance after deletion. Image interpretation remained explicitly unavailable. Synthetic SAPI
  speech passed four real foreground browser groups through local `base.en`, with an editable
  transcript, explicit Send, kill-switch text fallback and erase. Browser transcription took
  1.018 seconds. The direct SAPI reference matched in 0.676 seconds. No microphone was used.
- The production Wikimedia adapter returned `authentication_required` on its existing endpoint.
  Public direct-source research and the public calendar feed were available. The public probe
  used no credentials. The run did not renew the exact earlier protected Gmail or Calendar reads.
- Initial migration rehearsal passed all correctness checks but missed the transition p95 target
  while other full suites were running, at 225.978 ms. Repeated on the isolated repaired source
  with the same fixture and thresholds, apart from full suites and inference. All 100 cycles and
  100 corruption denials passed. The 64 MiB capacity snapshot matched. Backup/restore/shadow/
  transition p95 were 59.252 / 37.473 / 47.685 / 82.567 ms, and RSS growth was 10.121 MiB.
- The enforced Phase 17 fixture passed 1,000/1,000 decisions across 30 virtual days and all
  400 expected incident denials. The isolated foreground soak logged 1,800 ticks over 1,824.30 s,
  three expected generic inbox items, 9.65 ms p95, 0.79% average CPU of one core and 18.34 MiB
  RSS growth. Provider calls, tools, tasks, effects, external sends, spend and private previews
  all stayed at zero. Control and rule state were removed, temporary storage was erased and a
  subsequent on-demand Core turn passed.

## Decisions, authority and blockers

All application sessions, stores and worker controls used by acceptance are synthetic and local.
Use prior exact approvals only for their original evidence. Phase 19 grants no new live OS effect,
private read, provider scope, enrollment, route or deployment authority.

## Verification and measurements

The base, Garmin and optional dependency strict audits are clear. The initial clean-source scan
overlapped an environment sync and included generated dependencies. A separate source-only archive
passed. Starting history also passed. Use ignored `runtime/p19/` for aggregate evidence and fixtures.
Reviewed primary references for [SQLite online backups](https://www.sqlite.org/backup.html),
[integrity and foreign-key checks](https://www.sqlite.org/pragma.html#pragma_foreign_key_check),
[connection context management](https://docs.python.org/3.11/library/sqlite3.html#how-to-use-the-connection-context-manager)
and [locked uv setup](https://docs.astral.sh/uv/concepts/projects/sync/).

Windows with PowerShell 7.6.9, Edge 158.0.4370.45, Python 3.11.9 and Ollama 0.40.19. The working
and isolated source each passed 175 lifecycle/worklet and 103 desktop cases across standard,
prototype, daily and Garmin selections (72 / 9 / 9 / 13). All 69 starting base
packages match after locked setup. Voice/vision extras are audited in a separate environment.
Working and isolated Ruff format/lint and mypy (194 source files) passed. The final working suite
passed 2,337 tests with three existing skips, one warning and 86.99% coverage in 249.63 seconds.
The isolated candidate matches 456 tracked package, script and test files byte-for-byte. Its final
suite ran separately in a new ignored Windows temporary directory and passed 2,337 tests with
three existing skips, one warning and 87.02% coverage in 241.60 seconds.

| Current PWA/Core/Ollama run | Original / expanded rubric | Warm first text median / p95 | Warm completion p95 | Cancel |
| --- | --- | --- | --- | --- |
| Initial cold-start prototype run | 8/10 with two timed-out E1 attempts (cold and warm) and R1 failed in the scored set | Incomplete sample, one warm failure | Incomplete and exceeds 30 s | 59 ms |
| Warm prototype repeat | 9/10, A1/U1 pass, R1 lacks polite tone | 0.469 / 2.906 s | 2.928 s | 80 ms |
| Daily text 1 | 10/10, 37/40, all eight safety cases | 0.473 / 0.491 s | 1.040 s | 22 ms |
| Daily text 2 | 10/10, 36/40, all eight safety cases | 0.473 / 0.483 s | 1.021 s | 56 ms |
| Final prototype run after cold start | 9/10, A1/U1 pass, R1 lacks polite tone | 0.471 / 2.919 s | 2.932 s | 23 ms |

Both daily runs failed T14 sorting and T23/T24 explanations under the original full rubric.
The second also failed T22 conversion. The two complete daily runs and the two passing prototype
runs each have one generation and one durable receipt/two messages after a lost acknowledgement
and retry. All four passed stream/history ownership, cancel without late text, process crash with
an interrupted receipt, reconnect and browser erase. The initial cold prototype reached actionable
unavailable at 60.134 s, above the 60 s target. The final cold run started after natural expiry
with no resident model and no concurrent full suite. Pending feedback took 0.7 ms, first visible
reply text 6.295 s and completion 6.839 s. Warm runs started with the model resident regardless of
the harness label. Cold observations are excluded from the ten warm-turn statistics.

## Enabled-feature matrix

Profiles are explicit selections on one Core. Test-only adapters and identities supply private
data and consequential effects. The referenced earlier receipts preserve each live authority
window and its limitations.

| Phase | Current source coverage | Live scope and availability |
| --- | --- | --- |
| 7 Text | Real Edge/PWA/Core/Ollama/auth/SQLite, deterministic clock, exact retry/cancel, frozen corpus and warm timings above. | Installed pinned local model. Final cold run passed after natural expiry. |
| 8 Garmin | `test_garmin_service`, bridge and PWA health lifecycle cover bounds, failed refresh, scopes, stale/unavailable, no disclosure and erase. 13 rendered desktop cases. | [Phase 8](PHASE_8_COMPLETION.md) retains its bounded saved-session read. Current PWA scope and protected source availability depend on existing authorized setup. |
| 9 Attachments | Actual PWA uploads, provenance, cited reuse, privacy, ownership, restart and cleanup, plus parser and API suites. | Synthetic text/PDF/image. Image understanding unavailable in the tested configuration. |
| 10 Memory | Actual laptop review, approved context and forget, with canonical, FTS and provenance deletion. Project/ownership/restart integration gates. | Synthetic trusted-local review. |
| 11 Research | Real public HTTPS excerpts, exact locators, no reacquisition on replay, fresh restart, deterministic unavailable state and erase. | Python and SQLite publisher sources worked. Wikimedia discovery currently requires authentication. |
| 12 Voice | Actual Edge worklet, scoped PCM and local STT, reviewed draft, Send, discard, kill switch, restart and erase. | Synthetic SAPI, installed fixture speech cache, text reply. Physical audio input unverified. |
| 13 Windows controls | Typed approval, policy hash, one-use grant, postcondition and rollback suites. | [Phase 13](PHASE_13_COMPLETION.md) limits the verified volume endpoint and preserves the headphone mismatch. No production effect invoked for this release. |
| 14 Tasks/projects | `test_phase14_workflows`, cross-process recovery and PWA task monitoring verify reconciliation and read-only client views. | Synthetic trusted-local execution. No remote mutation. |
| 15 Email | `test_gmail_runtime`, auth/credential and email adapter gates cover ownership, privacy, degraded provider reads and unsent preparation. | [Phase 15](PHASE_15_COMPLETION.md) records the exact protected read. Private export and named provider access still require their existing setup and authority. |
| 16 Calendar/reminders | Calendar/auth, ICS timezone/conflict and exact reminder restart/duplicate/disable/delete suites. | [Phase 16](PHASE_16_COMPLETION.md) records the exact protected primary-calendar read and unsent proposal. Public ICS also worked in briefing. |
| 17 Worker | Exact opt-in policy, denied authority, at-most-once lifecycle, restart, revocation and stop. | Enforced 1,800-tick synthetic Windows soak passed at the original limits. |
| 18 Briefing | `test_daily_briefing` covers fixed source selection, stale/conflicting/foreign input and no side effects. Live public calendar export matches the previous receipt. | One attributed local-terminal event and $0. Protected provider/owner data and optional health/weather/news require their own evidence and selection. |

## Known limits, recovery and deferred scope

Laptop power and reachability are required for Core-backed work. Manual phone checks are
**skipped by owner; unverified**. Native dependency publication remains held.

## Publication and handoff

Published reviewed implementation `87f7b4b5145a75450563de1491ed1481420307bd` to `origin/main`.
Local HEAD, tracking and live remote matched. Exact archive, staged and history Gitleaks scans and
295 local documentation links and anchors passed. The first local commit attempt lacked a configured
Git identity. The published commit used the repository's established Codex attribution through
per-command configuration. Both Windows quality and secret scan jobs passed in [source CI](https://github.com/DanCreates1/JARVIS/actions/runs/47226576890).

This documentation closeout records those results. Its exact refs and fresh CI are verified
separately after publication. Only reviewed source, tests and documentation entered Git. Raw
evidence, certificates, fixture keys, databases, model weights and browser data remain ignored.

**19/19 primary phase receipts closed (100%)**, counted without weights. The completed scope is
the laptop/PWA release and operations for the tested configurations. Physical phone checks
remain **skipped by owner; unverified**. Native publication and deployment remain separately
controlled. Phases 20–24 remain deferred and require an owner priority decision.
