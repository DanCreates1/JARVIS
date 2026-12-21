# JARVIS

Windows laptop and PWA startup, diagnostics, recovery and maintenance are covered in the
[operations guide](docs/LAPTOP_PWA_OPERATIONS.md). For the exact scope of approved Windows effects,
see the [controlled Windows workflow](docs/CONTROLLED_WINDOWS.md).

The [iPhone Home Screen app](docs/LAPTOP_PWA_OPERATIONS.md#open-jarvis-on-iphone) uses the
`mobile-web` profile for local chat, files, optional dictation, scoped Garmin and task status,
and explicit public-source research.

Explicit Phase 12 foreground voice: `rtk proxy .\scripts\open-voice.cmd`.
Local speech, review/edit draft, explicit Send, text replies. Independent host voice controls
remain default off. [Capability and recovery](docs/FOREGROUND_VOICE.md).

Explicit Phase 11 public research: `rtk proxy .\scripts\open-research.cmd`.
Current public HTTPS source excerpts with exact citations, freshness and deterministic unavailable
states; no cloud model or automatic research storage. Wikimedia discovery remains blocked with
`authentication_required`. [Capability and recovery](docs/PUBLIC_RESEARCH.md).

## Current delivery — one numbered roadmap

[Master Roadmap](docs/JARVIS_MASTER_ROADMAP.md) owns all active phase IDs, scope, dependencies,
status and next work. Owner-selected [core architecture](docs/JARVIS_ARCHITECTURE.md#current-core-decision--2026-10-26):
**one modular Python Core on the Windows laptop, PWA first, SQLite/FTS5, replaceable adapters**.
Laptop must remain on/reachable. Private/uncertain content stays local; optional public cloud is
privacy-gated at **$0**. Native/server work remains deferred; held native/provider edits stay held.

Historical PROTO work maps to completed **Phases 1–5**. **Phase 6 complete**: architecture and
planning consolidated. **Phase 7 — Text quality and daily-use polish** is complete;
[daily text contract](docs/DAILY_TEXT.md) defines the explicit opt-in capability slice.
Use [Phase Execution](docs/PHASE_EXECUTION.md), [overview](docs/PHASE_OVERVIEW.md) and current
reports under `docs/phase-reports/current/`. Phases stay whole and finish in the same chat.
Old numerical/lettered/mobile/F-series IDs are legacy aliases. The
[old prototype plan](docs/PROTOTYPE_PLAN.md) and [acceptance receipt](docs/PROTO_2_2_EVIDENCE.md)
retain their original evidence.

Prototype acceptance remains **100% (10/10 groups)**; installed `qwen3:1.7b` scores **8/10**.
These limitations remain historical prototype evidence; daily text has separate Phase 7 qualification.
**Phase 8 — Private Garmin workspace complete:** explicit local profile, protected Core evidence,
automated scoped PWA lifecycle, large-output cleanup repair and release gates.
[Receipt](docs/phase-reports/current/PHASE_8_COMPLETION.md).
**Phase 9 — Files and attachments complete:** private-files profile, grounded text/PDF reuse,
explicit unavailable image understanding, recovery/security/release gates and fresh CI.
[Receipt](docs/phase-reports/current/PHASE_9_COMPLETION.md).
Use the [current phase ledger](docs/JARVIS_MASTER_ROADMAP.md#phase-ledger) for release status.
Manual phone checks are **skipped by owner; unverified**.
The capability catalog and dated records below are historical implementation references;
their phase numbers and next actions do not override the current master roadmap.

## Existing capability catalog

Text prototype launch and recovery: [one Windows profile](docs/PROTOTYPE_TEXT_RUNBOOK.md).
Run `rtk proxy .\scripts\open-local.cmd` from this checkout. Uses existing local Ollama and
authenticated PWA; no Garmin, native build, cloud provider or microphone required.

Daily text launch: `rtk proxy .\scripts\open-daily.cmd`. Same installed `qwen3:1.7b`, local-only
boundaries and PWA; separate generic quality guidance. Original prototype prompt stays unchanged.

Private Garmin launch: `rtk proxy .\scripts\open-garmin.cmd`.
[Capability and recovery](docs/PRIVATE_GARMIN.md): same local daily text plus explicit read-only
Garmin refresh; existing health-scoped identity required. No startup import, login or new scope.

Private files launch: `rtk proxy .\scripts\open-files.cmd`.
[Capability and recovery](docs/PRIVATE_FILES.md): local daily text plus deliberate text/PDF/image
selection, private processing and same-conversation reuse. Image understanding requires configured
installed local vision; otherwise unavailable. No cloud upload or automatic memory promotion.

Daily briefing: `rtk proxy uv run --locked jarvis briefing show --help`. Choose exact local
or protected sources and review the attributed result in the laptop terminal.
[Briefing setup and recovery](docs/DAILY_BRIEFING.md).

JARVIS is a privacy-aware hybrid assistant for Windows. Phases 1–8, Phases 9A–9C, and Phase 11 implement a
local deterministic privacy gate, configurable NVIDIA/Groq/Gemini/Ollama roles,
zero-cost fallback routing, durable SQLite state, audited read-only tools, CLI,
loopback browser chat, local push-to-talk speech, opt-in controlled Windows actions, bounded cited
public research, durable budgeted task graphs, default-off trigger policy and foreground runner, and a
loopback-only authenticated device identity
API, deny-by-default trusted browser boundary, offline-safe PWA shell with scoped resumable
transport, and tailnet-only TLS deployment. Sensitive and uncertain work remains local.

This repository is the source of truth for the project. Local model weights,
runtime databases, logs, generated media, and secrets do not belong in Git.

## Current verification status

As of 2026-09-16, Phases 4–8, the Phase 9 repository implementation, and Phase 11 are complete. Phase 1 genuine Ollama/NVIDIA token streaming and prior
optimized local latency evidence pass; Phase 1 remains formally blocked by fixed hosted NVIDIA
latency gates. The preserved 20/20 NVIDIA states still miss one or both targets. Fresh instrumented
requests place the long delay before response headers, while adaptive routing protects normal
product interaction without representing NVIDIA as faster. Phase 7A's implementation, synthetic
privacy gates, and bounded current camera/screen closeout pass. Phase 7 is complete with a pinned
local OpenCV DNN hand detector, diverse public real-image evaluation, a passing 30-minute target
camera soak, and Phase 7C's default-off gesture-to-proposal boundary. Clean-Windows bootstrap
and repository gates pass on an independent fresh GitHub Windows runner. Phase 2 now passes its
current authorized real-device, quality, kill, and soak closeout; Phase 3 still requires a
separately authorized current application/device smoke. See
[Phase Overview](docs/PHASE_OVERVIEW.md) and the phase reports for exact evidence. No threshold or
privacy/authority gate is waived by implementation status.

## Implemented Phase 1

The supported text vertical slice can:

- validate local storage, Ollama, configured cloud credentials, and live model catalogs;
- chat interactively from a terminal;
- chat from a loopback-only browser page and JSON/SSE API;
- stream visible Ollama/NVIDIA token deltas through CLI and browser SSE while persisting only the
  validated final assistant message;
- send one non-interactive message;
- route deterministic/direct work at Tier 0, simple/normal work to local Tier 1, responsive public
  cloud work to Tier 2, and latency-tolerant difficult public reasoning to NVIDIA Tier 3;
- reduce cloud prefill with local relevant-turn summaries, relevant approved memory, and
  query-relevant public tool schemas;
- inject compact programmatic current context only when relevant, including local date/time/day,
  configured approximate region, bounded internet reachability, device/session mode, and the exact
  active provider/model selected after routing;
- classify every production request before generation as `STATIC`, `LOCAL_CONTEXT`,
  `WEB_REQUIRED`, `PERSONAL_DATA_REQUIRED`, or `MULTI_SOURCE`; emit the content-free decision and
  inject bounded non-persistent guidance, with personal-data routes forced local;
- track rolling provider TTFT, completion latency, failures, `429`/`5xx`, quota, and temporary
  degradation without retaining prompt or response content;
- keep credentials, files, memory, communications, personal data, and uncertain content local;
- fall back on quota, model removal, or outage without entering paid service;
- persist and explicitly delete conversations and basic memory records; and
- expose only schema-validated, policy-approved read-only clock, system-status, and allowlisted
  text-file tools with audit records.

The incremental proactive/context-aware expansion audit and A–M checklist are tracked in
[Agentic Assistant Expansion](docs/AGENTIC_ASSISTANT_EXPANSION.md). Resume state is kept in the
compact [JARVIS checkpoint](docs/JARVIS_CHECKPOINT.md).

Phase C runs bounded volatile Phase 5 research only for public `WEB_REQUIRED` and `MULTI_SOURCE`
requests. Private or uncertain requests never reach remote search. Evidence includes nearby URL
citations, timestamps, conflicts, uncertainty, and a source-count status; failures leave explicit
missing-evidence guidance. Automatic reports are never stored or approved. Wikimedia is the
account-free default; a reviewed HTTPS SearXNG JSON endpoint is optional. Run fixed local gates:

```powershell
uv run python scripts/phase-b-freshness-benchmark.py
uv run python scripts/phase-c-automatic-research-benchmark.py --enforce
```

Phase D adds a read-only discovery view over the model tool and task-handler registries. Use
`jarvis tools list`, `jarvis tools list --name get_current_time`, or `jarvis tools list --json` to
inspect current registrations and their owners. Discovery does not invoke tools, schedule tasks,
issue grants, or change the Phase 3 broker boundary.

Phase F adds opt-in private local coding context: compact tracked-source maps, fresh HEAD-relative
diffs, content-validated in-memory map caching, and atomic metadata-only continuity checkpoints.
Configure an explicit repository root, then use `jarvis coding context`, `jarvis coding checkpoint`,
local CLI `jarvis chat 'repo: explain current changes'`, or `jarvis coding clear`.
Repository context forces local routing and skips automatic research. See
[Token and coding continuity](docs/TOKEN_CONTINUITY.md) for bounds, exclusions and recovery.

Phase G adds default-off local attachments: bounded UTF-8/text-PDF/PNG/JPEG upload, isolated
parsing, cited chunks, optional capability-checked local vision and deletion. Set
`JARVIS_ATTACHMENTS_ENABLED=true`, upload with `jarvis attachments upload`, then use
`jarvis chat -c CONVERSATION_ID --attachment ATTACHMENT_ID -m 'Explain relevant evidence'`.
Attachment conversations/follow-ups stay local and skip automatic research. See
[Attachments](docs/ATTACHMENTS.md) for settings, limits, lifecycle and cold-vision behavior.

Phase IA adds default-off local email exports: provider-neutral read/thread ports, extractive
summaries, quoted action/date candidates and volatile unsent drafts. Configure an explicit
`JARVIS_EMAIL_EXPORT_ROOT`, enable `JARVIS_EMAIL_ENABLED`, then use `jarvis email` or
`jarvis chat --email-thread THREAD_ID -m 'Summarize with message citations'`. Email conversations
and follow-ups stay private/local and suppress automatic research and memory capture.
Live provider access remains blocked on fresh authority. See [Email](docs/EMAIL.md).

## Implemented Phase 2

The optional local voice slice adds:

- explicit push-to-talk with visible capture state and a persistent software kill switch;
- provider-neutral audio, VAD, STT, TTS, wake-word, and output contracts;
- CPU/int8 faster-whisper, Silero VAD, Windows SAPI speech, and optional openWakeWord ONNX;
- persisted stable input/output endpoint selection and voice diagnostics;
- phrase-streamed output, speech interruption, render-reference suppression, cancellation,
  bounded audio/events, and text fallback; and
- a local WER/latency/trigger/barge-in/device/soak benchmark harness.

Wake-word and clap always-listening are hard-disabled in configuration. Detection foundations emit
untrusted typed intents; they cannot approve or execute a computer action. Vision, remote network
access, general desktop automation, and graphical clients remain later milestones.

## Implemented Phase 3

Controlled computer access adds:

- dual default-off host gates and a dedicated controlled-file root;
- deterministic permission Levels 0–4, with Levels 3–4 unavailable in shipped policy;
- exact trusted-terminal approval, expiring one-use grants, restart-safe SQLite authority state,
  append-only sanitized lifecycle audit, and live policy kill checks;
- fixed enrolled app/app-group launch, Core Audio volume, global media keys, bounded clipboard,
  configured browser targets, filename search, printer status, controlled text printing, and one
  reversible same-volume file move;
- file/executable identity and SHA-256 revalidation, no shell/elevation, output/time limits,
  postcondition evidence, guarded recovery, cancellation receipts, and hostile-input tests; and
- an allowlisted acoustic-intent proposal gate that never grants authority.

Computer actions are disabled by default. See
[Controlled Computer Access](docs/CONTROLLED_COMPUTER_ACCESS.md) before enabling either gate.

## Implemented Phase 4

Durable memory adds:

- host-isolated working, episodic, profile, semantic, and task records in SQLite;
- extraction candidates that cannot enter retrieval until exact trusted confirmation;
- typed provenance, trust, confidence, sensitivity, retention, correction lineage, conflicts,
  derivation links, append-only events, and content-free deletion tombstones;
- SQLite FTS5 retrieval with relevance, recency, confidence, and trust scoring plus bounded prompt
  projection and visible retrieval reasons;
- explicit remember, promote, reject, correct, conflict-resolution, retention, export, expiry, and
  transitive-forget workflows in the CLI and loopback API; and
- golden, poisoning, contradiction, host-isolation, migration, backup/restore, corrupt-record,
  concurrency, performance, storage-growth, and deletion-completeness tests.

Private or unknown retrieved context forces local routing. FTS5 met the declared quality and
latency targets, so no embedding model, vector extension, or external memory service was added.

## Implemented Phase 5

Research and self-education adds:

- provider-neutral discovery, acquisition, parsing, synthesis, citation, and storage contracts;
- public-DNS validation, validated-IP/SNI-pinned HTTPS fetching, manual redirects, and hard
  source/domain/byte/time/content limits;
- short-lived isolated HTML/plain/PDF parsing with no action tools and bounded PDF resources;
- exact source-span citations, visible uncertainty/conflicts, and deterministic extractive fallback;
- volatile-by-default runs plus exact one-use host approval for a separate untrusted research ledger;
- host-scoped inspection, FTS5 search, supersession, revalidation, unanswered questions, exclusive
  export, and transitive deletion through CLI and loopback browser/API; and
- a fixed 30-sample benchmark covering citation, entailment, diversity, freshness, conflicts,
  injection resistance, reproducibility, failure rate, and latency.

## Implemented Phase 6

Planning and bounded tasks add:

- immutable validated DAGs with owner, host, provenance, deadline, dependencies, budgets, attempts,
  outputs, checkpoints, and ordered lifecycle events;
- hard ceilings for steps, wall time, tokens, provider requests, retries, tool calls, zero cloud
  cost, and four-way read-only concurrency;
- explicit foreground execution, pause/resume/cancel, classified retries, partial failure,
  compensation hooks, and restart reconciliation without blind effect replay;
- approved-research metadata inspection and exact Phase 3 one-use grant execution through fixed
  handlers; and
- CLI lifecycle/export/deletion controls plus loopback preview/inspection/pause/cancel endpoints.

Task execution is disabled by default. See [Bounded Tasks](docs/BOUNDED_TASKS.md).

## Implemented Phase 7

The optional local capture boundary adds:

- strict camera/screen-region requests with exact source, purpose, region, RGB24 format, FPS,
  frame-count, duration, timeout, and ephemeral-only retention;
- dual default-off controls, a foreground-only command, visible indicator-before-open ordering,
  one-session concurrency, cancellation, and a persistent software kill switch;
- isolated OpenCV camera and Pillow screen workers that receive no JARVIS/provider secrets;
- immediate controller-owned frame-buffer clearing with no images, hashes, thumbnails, OCR, or
  pixel values stored or logged; and
- camera-independent fakes, privacy abuse tests, diagnostics, and a fixed boundary benchmark.

Phase 7B adds a pinned, checksum-verified OpenCV Zoo ONNX palm/hand-pose detector behind the
provider-neutral landmark/gesture core, with calibrated thresholds, static-pose
debounce, roll-motion consistency, cooldown, release/re-arm, and strict uncertainty denial. Phase
7C adds an exact default-off bridge from content-free gesture observations to Phase 3 Level 1
proposals: fist cancel, palm play/pause, pinch mute-toggle, and finger-roll 5% volume steps. It
cannot approve or execute an action. Detection is explicit foreground-only; no camera listener
ships. MediaPipe Tasks is not used, avoiding its runtime metrics/consent boundary. See [Vision Capture Privacy Boundary](docs/VISION_CAPTURE.md)
and [Local Gesture Recognition](docs/GESTURE_RECOGNITION.md).

Final target evidence: 17,891 ephemeral camera frames over 1,800.25 seconds at 9.938 FPS, detector
p95 7.734 ms, frame-to-proposal pipeline p50/p95 6.907/7.757 ms, average CPU 7.999%, 12.19 MiB RSS
growth, and zero false activations, proposals, authority violations, retained media, cloud calls,
or OS effects. Public HaGRID examples supplied the diverse real-image matrix; fixture pixels remain
outside Git.

## Implemented Phase 8

The remote identity foundation adds:

- a versioned `/api/v1` identity contract while every listener remains loopback-only;
- locally authorized, five-minute one-use enrollment for unique Ed25519 device keys;
- 15-minute opaque sessions stored only by token digest and bound to device, key version, audience,
  and exact scopes;
- signed-request coverage for method, authority, raw path/query, body digest, time, nonce, audience,
  device, key version, and token digest, with atomic restart-safe replay rejection;
- proof-of-possession key rotation, immediate local device/session revocation, and sanitized bounded
  lifecycle audit; and
- trusted-local CLI inventory, audit, enrollment, and lost-device recovery.

Phase 8B adds:

- signed browser bootstrap into type-separated, durable 15-minute sessions;
- `Secure`, `HttpOnly`, host-only, `SameSite=Strict` cookies and separately hashed one-time CSRF
  material;
- exact configured HTTPS origin enforcement, strict credentialed CORS/preflight, API CSP without
  `unsafe-inline`, and comprehensive browser security headers;
- bounded streamed bodies, headers, paths, queries, per-IP/identity rates, and limiter state; and
- exact recent-device low-risk approval binding, with Levels 2-4 forced to the trusted local host.

Phase 8C adds:

- an installable responsive `/app/` shell with strict same-origin CSP and a five-asset,
  250-KiB-bounded offline cache that excludes all API/user data;
- browser-generated non-exportable Ed25519 private keys in dedicated IndexedDB and exact signed
  enrollment/session bootstrap;
- scope-separated device status, status-only task summaries, and idempotent chat transport;
- session-owned desired subscriptions with bounded private in-memory events, monotonic SSE cursors,
  network-flap retry, cursor-gap rejection, and clean restart resubscription;
- generic opt-in notifications, single-tab stream ownership, no offline effect queue, and complete
  online logout/site-data cleanup.

Phase 8D adds a one-replica Tailscale Serve deployment that terminates trusted HTTPS and proxies
only to JARVIS on `127.0.0.1`. Funnel, LAN/public binding, broad firewall rules, and public access
remain forbidden. A physical iPhone passed installation, minimum-scope enrollment, chat,
minimized status/tasks, notification/cache privacy, network loss/reconnect, restart, immediate
revocation, offline erase, fresh-key re-enrollment, teardown, and recovery. A no-overwrite verified
SQLite backup and fail-closed owned-route rollback cover recovery.

Remote voice, persistent push, remote effects, and multi-replica deployment remain disabled. See
[Remote Identity and API Boundary](docs/REMOTE_ACCESS.md).

## Native mobile foundation

The current $0 phone path uses Home Screen PWA shell v11 with persistent **Chat / Garmin / Settings**
navigation. Chat includes conversation and tasks; Settings holds enrollment, connection and logout.
Navigation preserves in-flight work and makes no API requests. See [F12 navigation](docs/PWA_F12_NAVIGATION.md)
and [PWA Garmin setup](docs/PWA_GARMIN.md). Optional [F13 local push-to-talk](docs/PWA_F13_PUSH_TO_TALK.md)
fills an editable draft; existing explicit Send remains required. Production voice stays default off.
[F14 assistant workflows](docs/PWA_F14_WORKFLOWS.md) add bounded photo/PDF/text uploads with previews,
Core-owned history search, separate memory-only conversation drafts, and task details/progress/recovery.
Attachments commit only on Send and retain existing local/private routing. Remote task cancellation
stays disabled because existing task scope is read-only. Production controls remain default off.
Manual phone checks are skipped by owner; unverified.
Native build acceptance remains deferred under
the no-Mac, no-paid-membership constraint.

Mobile M1 adds an isolated Expo SDK 57, React Native 0.86, TypeScript, and Expo Router workspace
with an independent locked quality/CI gate. M2A adds authority-bound enrollment v2, additive client
capability metadata, and shared Python/TypeScript Ed25519 signing vectors. M2B adds QR/manual pairing,
device-only SecureStore identity, Expo Crypto key generation, signed short-session creation/refresh,
authenticated status, logout, credential erase, and staged crash-recoverable key rotation behind
an explicit `key.rotate` scope. Bearer tokens remain memory-only. JARVIS Core remains the canonical
brain and authority; enrollment v1 and the PWA remain supported. Physical iPhone Expo Go launch
passed; live Tailscale pairing, rotation, and recovery remain M2C work.

See [Native Mobile Architecture](docs/MOBILE_ARCHITECTURE.md),
[Native Mobile Phases](docs/MOBILE_PHASES.md), and
[M1 progress evidence](docs/phase-reports/MOBILE_M1_PROGRESS.md), and
[M2 progress evidence](docs/phase-reports/MOBILE_M2_PROGRESS.md).

## Implemented Phase 9A

The server-migration boundary now adds:

- validated `local-only`, `split`, and `server-primary` manifests with one exact owner for every
  shared state and device-effect domain;
- explicit primary-core, gateway, device-node, and bounded offline-core roles;
- protocol `1.0` capability negotiation bound to the Phase 8 signed host/device/session/audience,
  exact topology epoch/digest, and signed minimum version;
- capability grants limited to the intersection of caller offer, configured node allowance, and
  server registry, with no caller role/owner claims; and
- content-free negotiation audit plus fail-closed downgrade, replay, stale, revoked, mismatch,
  loss, and unsupported-capability behavior.

Runtime configuration remains hard-locked to `local-only`. Phase 9A does not migrate data, start a
server, add PostgreSQL, or permit another writer/replica. See
[Phase 9A Topology and Protocol Boundary](docs/PHASE_9A_TOPOLOGY.md).

## Implemented Phase 9B

The migration recovery boundary adds:

- no-overwrite SQLite online snapshots encrypted with per-bundle HKDF-derived AES-256-GCM keys;
- separate caller-owned 256-bit key files and authenticated private manifests bound to exact
  topology digest, epoch, source/target owner, migrations, schema, hashes, and table row state;
- authenticate-before-use restore with SHA-256, migration/schema, logical table,
  `integrity_check`, and `foreign_key_check` verification;
- layout-independent source/target shadow comparison and exclusive source-drift/writer-lock checks;
  and
- chained content-free cutover and rollback receipts selecting one owner without changing either
  database or activating runtime topology.

At Phase 9B close the runtime remained hard-locked to `local-only`; Phase 9C now supplies the
required enforcement boundary. See
[Phase 9B Migration and Recovery](docs/PHASE_9B_MIGRATION.md).

## Implemented Phase 9C

The deployment/resilience boundary adds exact release/Python/topology/receipt/database manifests,
monotonic activation/update/rollback state, fail-before-store startup validation, immutable release
staging, compare-and-swap promotion/rollback, status-only health, bounded content-free telemetry,
and deterministic partition/chaos gates. Local-only remains default. Remote profiles require every
pinned path and digest plus a valid Phase 9B owner receipt. One core replica and loopback binding
remain mandatory. Real server/Tailscale/systemd activation still needs separate operator authority.
See [Phase 9C Deployment and Recovery](docs/PHASE_9C_DEPLOYMENT.md).

## Implemented Phase 10A foundation

The vendor-neutral `jarvis.wearables` boundary defines versioned audio input/output, display,
camera, input, notification, and health capabilities. Discovery and negotiation grant no execution
authority. Every operation requires an exact, expiring host/device/session/capability grant plus
fixed data classification, purpose, resource limits, visible camera/microphone indication,
ephemeral retention, and no cloud disclosure. A deterministic simulator provides disconnect,
revocation, removal, replay, version, permission, and resource-limit coverage without vendor code
or hardware. Meta glasses integration is owner-deferred to the future-feature backlog. No Meta SDK,
phone bridge, mobile project, credential, device enrollment, media, or health integration is active.

See [Phase 10A Feasibility, Access, and License Matrix](docs/PHASE_10A_FEASIBILITY.md) and
[ADR 0006](docs/adr/0006-generic-wearable-boundary.md).

Phase 10A also freezes two cross-cutting product boundaries. `jarvis.research.freshness` labels
cited answers as live, fresh cache, or bounded stale-offline using explicit source timestamps and
expiration; expired online evidence requires refresh and conflicts stay visible. `jarvis.maintenance`
supports default proposal-only suggestions and optional allowlisted low-risk isolated work. It
cannot authorize production, alter protected safety/permission/identity surfaces, install software,
spend money, or contact people. See
[Phase 10A Live Knowledge and Controlled Maintenance](docs/PHASE_10A_PRODUCT_REQUIREMENTS.md).

## Implemented Phase 11

Bounded proactivity adds strict user-authored once, daily, and event trigger contracts;
IANA timezone, DST-fold, expiry, quiet-hour, clock-skew, feature, rate, attention, and duplicate
policy; exact trusted-terminal activation bound to rule version and proposal digest; host-isolated
restart-safe SQLite lifecycle state; and content-free audit, export, disable, and transitive deletion.
Global, per-feature, foreground-runner, and task-handoff controls default off. An eligible occurrence
creates only inert metadata. One explicit foreground tick can claim it with a bounded lease and add
one generic local inbox item. Optional accept records an exact budget-checked Phase 6 handoff but
does not execute the task or bind approval. No daemon, provider/tool call, effect, external
notification sender, cloud disclosure, or candidate-content retention exists. See
[Bounded Foreground Proactivity](docs/PROACTIVITY.md).

Phase 11C gives each ready candidate one durable local/device owner. The existing authenticated PWA
is the sole adapter. Device claims, renewals, releases, and exact handoffs use short leases and
optimistic versions. Access intersects process/global gates, persistent local enable, enrolled
identity/session scope, exact audience, feature allowlist, and local device binding. Lease expiry,
binding/device revocation, and the local kill switch reclaim ownership without executing anything.

Phase 11D closes the aggregate phase with a fixed 30-virtual-day, 1,000-decision simulation, 101
recovery incidents, and a 1,800-cycle foreground soak. It adds a local content-minimized
`proactive explain` view for why a candidate exists, declared versus actually used data, tools,
providers, and effective audience. The enforced closeout produced zero false, quiet-hour, disabled,
duplicate, cloud, tool, task, effect, external-send, cost, private-field, or retained-content
activity. Removing all proactive state left normal on-demand conversation and deletion intact.

## Model strategy

| Role | Target default | Use |
| --- | --- | --- |
| `Tier 0` | Deterministic tools/direct results | Commands and direct actions needing no model; cache use only where an owning tool defines safe freshness |
| `Tier 1 / LOCAL` | Ollama `qwen3:0.6b` | Simple/normal, latency-sensitive, private, uncertain, and offline work |
| `Tier 2 / FAST, PRIMARY` | Groq `openai/gpt-oss-20b`, `qwen/qwen3.6-27b` | Public work exceeding local capability but needing responsive interaction |
| `Tier 3 / REASONING` | NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` | Difficult public reasoning and long-running work where latency is acceptable |

A deterministic local gate must classify sensitivity before any cloud request.
Initial cloud spend is hard-capped at `$0`; quota exhaustion, outage, or model
retirement falls back to another free/local role or returns a capacity error.
NVIDIA trial APIs must never receive sensitive, confidential, or personal content;
the local privacy gate keeps that work on Ollama. Model IDs and access are checked
against live provider catalogs at startup.

NVIDIA uses one process-lifetime pooled `httpx.AsyncClient`, one concurrent request, no aggressive
cloud retry, and phase-resolved request telemetry. When its rolling tail latency is severely
degraded, automatic deep-reasoning routes temporarily try responsive alternatives first. An
explicit NVIDIA role request remains available for deliberate deep work and provider-specific
benchmarking. Once any provider emits visible output, fallback stops; voice therefore receives one
provider-owned answer and no competing provider speech. Current voice emits no generic filler.

All mappings are configuration-driven. Without confirmed free-tier credentials,
cloud roles remain disabled and every request uses local Ollama. `jarvis doctor`
checks configured model IDs against live provider catalogs without printing keys.

## Requirements

- Windows 10 or Windows 11
- PowerShell 5.1 or newer
- Git
- [`uv`](https://docs.astral.sh/uv/)
- [Ollama for Windows](https://ollama.com/download/windows)
- Optional NVIDIA API Catalog trial key for the difficult-work cloud role

Python 3.11 is selected by `.python-version` and can be installed by `uv`. Do not
install Python packages globally.

## Quick start

This workstation's operational checkout is `C:\Users\poyan\Desktop\JARVIS Desktop`.
See [local Desktop migration](docs/LOCAL_DESKTOP_MIGRATION.md) for the launcher, private
preservation evidence, verification, Codex reopening, and source-removal blockers.

```powershell
git clone https://github.com/DanCreates1/JARVIS.git
Set-Location JARVIS
./scripts/bootstrap.ps1
./scripts/setup-model.ps1
```

The default local model is `qwen3:0.6b`. `nemotron-3-nano:4b` remains a supported live-smoke
compatibility model. Then verify the installation:

```powershell
uv run jarvis doctor
```

Start an interactive session:

```powershell
uv run jarvis chat
```

Or start loopback browser chat:

```powershell
uv run jarvis serve
```

Or send a single message:

```powershell
uv run jarvis chat --message "Summarize what you can do."
```

Inspect and manage durable memory locally:

```powershell
uv run jarvis memory list
uv run jarvis memory search "printer preference"
uv run jarvis memory remember profile "Prefer concise responses" --key profile.response-style
uv run jarvis memory export .\jarvis-memory-export.json
```

Use `uv run jarvis memory --help` for confirmation, correction, conflict, retention, expiry, and
forget commands. Exports use exclusive creation and never overwrite an existing file.

Run bounded public research. Results are volatile unless `--store` explicitly approves the exact
displayed report:

```powershell
uv run jarvis research run "What is Python?" --max-sources 3 --max-fetches 6
uv run jarvis research run "What is Python?" --store
uv run jarvis research list
uv run jarvis research search "Python"
uv run jarvis research export .\jarvis-research-export.json
```

Use `uv run jarvis research --help` for report inspection, source revalidation, unanswered
questions, and exact source deletion. External text and PDFs remain untrusted; stored research is
kept separate from trusted memory.

Install and set up optional local voice support:

```powershell
uv sync --locked --extra voice
uv run jarvis voice setup
uv run jarvis voice devices
uv run jarvis voice select --input-device-id <stable-input-id> --output-device-id <stable-output-id>
uv run jarvis voice doctor
uv run jarvis voice enable
uv run jarvis voice push-to-talk
uv run jarvis voice disable
```

`voice setup` explicitly downloads public STT/wake assets to private application-data storage.
Raw microphone PCM stays in memory for the bounded turn and is discarded. `voice disable` is the
software kill command; text chat keeps working.

Install and inspect optional vision capture without opening a source:

```powershell
uv sync --locked --extra vision
uv run jarvis vision setup
uv run jarvis vision status
uv run jarvis vision doctor
```

Capture remains unavailable until both the environment gate and persistent software control are
explicitly enabled. `vision setup` downloads two pinned, checksum-verified ONNX files into private
application data; it never opens a source. Read the privacy guide before running `jarvis vision
capture` or `jarvis vision gestures`.

If `uv` is not installed and Windows Package Manager is available, installation
can be requested explicitly:

```powershell
./scripts/bootstrap.ps1 -InstallUv
```

The bootstrap script never installs Ollama or downloads a model implicitly.

## Configuration

JARVIS uses environment variables prefixed with `JARVIS_`. Copy the example only
when local overrides are needed:

```powershell
Copy-Item .env.example .env
```

The main settings are:

| Variable | Default | Purpose |
| --- | --- | --- |
| `JARVIS_OLLAMA_MODEL` | `qwen3:0.6b` | Ollama model used for chat |
| `JARVIS_LOCAL_MODEL` | `qwen3:0.6b` | Preferred local-role model; overrides compatibility alias above |
| `JARVIS_OLLAMA_BASE_URL` | `http://127.0.0.1:11434` | Local Ollama endpoint |
| `JARVIS_OLLAMA_CONTEXT_TOKENS` | `4096` | Bounded active local context |
| `JARVIS_OLLAMA_MAX_OUTPUT_TOKENS` | `512` | Local generation ceiling |
| `JARVIS_OLLAMA_KEEP_ALIVE` | `5m` | Ollama residency policy |
| `JARVIS_FAST_MODEL` | `openai/gpt-oss-20b` | Groq fast role |
| `JARVIS_PRIMARY_MODEL` | `qwen/qwen3.6-27b` | Groq primary preview role |
| `JARVIS_REASONING_MODEL` | `nvidia/nemotron-3.5-lightning-30b-a3b` | NVIDIA hosted reasoning role |
| `JARVIS_NVIDIA_MAX_OUTPUT_TOKENS` | `1024` | Hosted thinking-request output ceiling |
| `JARVIS_NVIDIA_NON_REASONING_MAX_OUTPUT_TOKENS` | `256` | Hosted non-thinking output ceiling |
| `JARVIS_NVIDIA_REASONING_BUDGET_TOKENS` | `256` | Hosted hidden-reasoning budget when thinking is enabled |
| `JARVIS_NVIDIA_MAX_REQUESTS_PER_MINUTE` | `30` | Conservative local request guard; account cap is shown in NVIDIA UI |
| `JARVIS_NVIDIA_MAX_CONCURRENCY` | `1` | Maximum simultaneous NVIDIA requests |
| `JARVIS_CONTEXT_RECENT_MESSAGE_LIMIT` | `8` | Recent messages retained verbatim before local relevant-turn summarization |
| `JARVIS_CONTEXT_SUMMARY_MAX_CHARS` | `2000` | Bound for local extractive older-turn summary |
| `JARVIS_SIMPLE_LOCAL_LATENCY_BUDGET_MS` | `3000` | Simple local routing/health budget |
| `JARVIS_NORMAL_VOICE_LATENCY_BUDGET_MS` | `2500` | Normal voice response budget |
| `JARVIS_FAST_CLOUD_LATENCY_BUDGET_MS` | `2500` | Responsive cloud routing/health budget |
| `JARVIS_DEEP_REASONING_LATENCY_BUDGET_MS` | `7000` | Latency-tolerant reasoning budget |
| `JARVIS_PROVIDER_HEALTH_WINDOW_SIZE` | `50` | Bounded rolling provider observations |
| `JARVIS_PROVIDER_DEGRADATION_SECONDS` | `120` | Temporary provider-degradation interval |
| `JARVIS_CLOUD_POLICY` | `privacy_aware` | Use cloud only after local public-content classification |
| `JARVIS_MAX_CLOUD_COST_USD` | `0` | Hard Phase 1 budget; any other value is rejected |
| `JARVIS_WEB_HOST` | `127.0.0.1` | Browser/API bind; Phase 1 rejects non-loopback hosts |
| `JARVIS_TOPOLOGY_PROFILE` | `local-only` | Remote profile requires complete Phase 9C receipt enforcement |
| `JARVIS_TOPOLOGY_NODE_ID` | `node:local-core` | Stable local primary-core node identifier |
| `JARVIS_TOPOLOGY_EPOCH` | `1` | Ownership manifest generation; change forces renegotiation |
| `JARVIS_TOPOLOGY_CAPABILITIES` | fixed local capability list | Capabilities owned by the local-only node |
| `JARVIS_DEPLOYMENT_ENFORCED` | `false` | Require exact Phase 9C control documents before startup |
| `JARVIS_DEPLOYMENT_ROLE` | `local-core` | Must match topology node and deployment manifest |
| `JARVIS_DATA_DIR` | platform default | Override the private runtime data directory |
| `JARVIS_MEMORY_RETRIEVAL_ENABLED` | `true` | Project committed host memory into bounded local context; `false` preserves data but disables retrieval |
| `JARVIS_RESEARCH_ENABLED` | `true` | Enable bounded public research; `false` retains approved ledger data for recovery |
| `JARVIS_RESEARCH_SEARCH_PROVIDER` | `wikimedia` | Account-free Wikimedia or configured `searxng` general-web adapter |
| `JARVIS_RESEARCH_SEARCH_ENDPOINT` | Wikimedia API | HTTPS search endpoint; set explicitly for `searxng` |
| `JARVIS_AUTOMATIC_RESEARCH_ENABLED` | `true` | Separate chat research gate; `false` leaves explicit manual Phase 5 research available |
| `JARVIS_AUTOMATIC_RESEARCH_MAX_SOURCES` | `4` | Per-turn source ceiling |
| `JARVIS_AUTOMATIC_RESEARCH_MAX_FETCHES` | `8` | Per-turn fetch ceiling |
| `JARVIS_AUTOMATIC_RESEARCH_DEADLINE_SECONDS` | `45` | Per-turn research deadline |
| `JARVIS_AUTOMATIC_RESEARCH_MAX_PROJECTION_CHARS` | `20000` | Volatile answer-context character ceiling |
| `JARVIS_AUTOMATIC_RESEARCH_MAX_AGE_SECONDS` | `3600` | Evidence freshness window |
| `JARVIS_RESEARCH_PENDING_TTL_SECONDS` | `900` | Expiry for volatile reports awaiting exact storage approval |
| `JARVIS_PROACTIVITY_ENABLED` | `false` | Global Phase 11 policy gate; activation still starts no runner |
| `JARVIS_PROACTIVITY_ENABLED_FEATURES` | `[]` | JSON array of exact enabled features; empty denies all features |
| `JARVIS_PROACTIVITY_RUNNER_ENABLED` | `false` | Permit only explicit foreground `proactive tick` calls; no daemon |
| `JARVIS_PROACTIVITY_TASK_HANDOFF_ENABLED` | `false` | Permit exact task handoff recording; never execute or approve task |
| `JARVIS_PROACTIVITY_PWA_ADAPTER_ENABLED` | `false` | Process gate for scoped Phase 8 PWA ownership API; local enable and binding remain required |
| `JARVIS_PROACTIVITY_DEVICE_LEASE_SECONDS` | `60` | Renewable device-owner lease, constrained to 30–300 seconds |
| `JARVIS_PROACTIVITY_RUNNER_LEASE_SECONDS` | `30` | Single-owner pre-delivery lease, constrained to 1–60 seconds |
| `JARVIS_PROACTIVITY_NOTIFICATION_TTL_SECONDS` | `3600` | Generic local inbox lifetime, constrained to 60–86,400 seconds |
| `JARVIS_PROACTIVITY_MAX_SNOOZE_SECONDS` | `86400` | Host snooze ceiling, constrained to 60–86,400 seconds |
| `JARVIS_PROACTIVITY_MAX_CANDIDATES_PER_HOUR` | `6` | Fixed host candidate ceiling |
| `JARVIS_PROACTIVITY_MAX_CANDIDATES_PER_DAY` | `24` | Fixed host candidate ceiling |
| `JARVIS_PROACTIVITY_MAX_ATTENTION_SECONDS_PER_DAY` | `300` | Fixed host attention ceiling |
| `JARVIS_PROACTIVITY_MAX_RULE_LIFETIME_DAYS` | `30` | Maximum proposal lifetime |
| `JARVIS_PROACTIVITY_CLOCK_SKEW_SECONDS` | `300` | Maximum accepted trigger clock skew |
| `JARVIS_LOG_LEVEL` | `INFO` | Application log verbosity |
| `JARVIS_VOICE_STT_MODEL` | `base.en` | Local faster-whisper model downloaded by explicit voice setup |
| `JARVIS_VOICE_STT_CPU_THREADS` | `4` | CPU threads reserved for local transcription |
| `JARVIS_VOICE_MAX_CAPTURE_SECONDS` | `30` | Hard duration limit for one push-to-talk clip |
| `JARVIS_VOICE_BARGE_IN_ENABLED` | `true` | Stop speech output when new host speech is detected |
| `JARVIS_VOICE_ALWAYS_LISTENING_ENABLED` | `false` | Hard-disabled; `true` is rejected by configuration |
| `JARVIS_VOICE_ACOUSTIC_ALWAYS_LISTENING_ENABLED` | `false` | Hard-disabled; `true` is rejected by configuration |
| `JARVIS_VISION_CAPTURE_ENABLED` | `false` | Host gate for explicit foreground bounded capture; persistent `jarvis vision enable` is also required |

To enable NVIDIA, set `JARVIS_NVIDIA_API_KEY` (or NVIDIA's sample-code alias
`NVIDIA_API_KEY`), `JARVIS_NVIDIA_FREE_TIER_CONFIRMED=true`, and
`JARVIS_NVIDIA_TRIAL_TERMS_ACKNOWLEDGED=true`. The model receives only content
classified public. NVIDIA does not publish one fixed trial limit: the model/account
limit appears in the API Catalog account UI, and HTTP 429 automatically falls back local.

To enable Groq, set `JARVIS_GROQ_API_KEY` and
`JARVIS_GROQ_FREE_TIER_CONFIRMED=true`. To enable Gemini, set
`JARVIS_GEMINI_API_KEY`, `JARVIS_GEMINI_FREE_TIER_CONFIRMED=true`, and
`JARVIS_GEMINI_UNPAID_DATA_TERMS_ACKNOWLEDGED=true`. These confirmations fail
closed; they do not technically inspect provider billing settings. Use credentials
from billing-disabled projects, enable Groq Zero Data Retention, and verify quotas
in provider consoles. Never send sensitive data to unpaid Gemini.

By default, mutable state belongs under current user's local application-data
directory, not this checkout. Prefer OS/process secret storage; never commit `.env`.

## Development

Install the locked environment, then run all local checks:

```powershell
uv sync --locked
./scripts/quality.ps1
```

For voice development, use `uv sync --locked --extra voice` after the base quality script; a plain
sync intentionally restores the lightweight text-only environment.

For vision-capture development, use `uv sync --locked --extra vision`; a plain sync also removes
this optional extra.

Formatting changes are opt-in:

```powershell
./scripts/quality.ps1 -Fix
```

The quality gate checks the lock file, formatting, linting, type checking,
tests, dependency vulnerabilities, and—when installed locally—Gitleaks. CI
always performs secret scanning.

## Documentation

- [Phase overview and status](docs/PHASE_OVERVIEW.md)
- [Phase 2 voice completion evidence](docs/phase-reports/PHASE_2_COMPLETION.md)
- [Phase 5 research completion evidence](docs/phase-reports/PHASE_5_COMPLETION.md)
- [Phase C automatic research completion evidence](docs/phase-reports/PHASE_C_COMPLETION.md)
- [Phase D unified tool registry completion evidence](docs/phase-reports/PHASE_D_COMPLETION.md)
- [Phase 6 planning completion evidence](docs/phase-reports/PHASE_6_COMPLETION.md)
- [Phase 6 bounded task operator guide](docs/BOUNDED_TASKS.md)
- [Phase 7A vision capture privacy boundary](docs/VISION_CAPTURE.md)
- [Phase 7B local gesture core](docs/GESTURE_RECOGNITION.md)
- [Phase 7B synthetic dataset card](docs/PHASE_7B_DATASET_CARD.md)
- [Phase 7 completion evidence](docs/phase-reports/PHASE_7_COMPLETION.md)
- [Phase 9C deployment/resilience runbook](docs/PHASE_9C_DEPLOYMENT.md)
- [Phase 10A feasibility/access/license matrix](docs/PHASE_10A_FEASIBILITY.md)
- [Phase 10A live-knowledge and controlled-maintenance requirements](docs/PHASE_10A_PRODUCT_REQUIREMENTS.md)
- [Phase 10 progress evidence](docs/phase-reports/PHASE_10_PROGRESS.md)
- [Phase 11 bounded foreground proactivity guide](docs/PROACTIVITY.md)
- [Phase 11 completion evidence](docs/phase-reports/PHASE_11_COMPLETION.md)
- [Codex phase execution playbook](docs/CODEX_PHASE_PLAYBOOK.md)
- [External repository comparison](docs/EXTERNAL_REPOSITORY_COMPARISON.md)
- [Hands-free control plan](docs/HANDS_FREE_CONTROL.md)
- [Architecture](docs/architecture.md)
- [Security model](docs/security.md)
- [Windows setup](docs/setup-windows.md)
- [Roadmap](docs/roadmap.md)
- [Master roadmap](docs/JARVIS_MASTER_ROADMAP.md)
- [Technology decisions](docs/TECHNOLOGY_DECISIONS.md)
- [Security architecture](docs/SECURITY_MODEL.md)
- [Architecture decisions](docs/adr/0001-modular-monolith.md)

## Project principles

- Privacy-aware hybrid: cloud only after local non-sensitive classification;
  private/offline work remains local.
- Initial cloud cost is exactly `$0`; paid fallback is prohibited.
- Model output is untrusted data, never authorization.
- Tools are deny-by-default and validated before execution.
- Core behavior is testable without a GPU, microphone, model download, or
  network connection.
- Runtime state and large model files remain outside Git.


Phase 10: [Inspectable memory and project context](docs/PRIVATE_MEMORY.md).
Run `rtk proxy .\scripts\open-memory.cmd`; trusted-laptop review lives at `/memory`.
Remote chat scopes do not grant memory approval. Project context stays explicit-root/CLI-only.
