# JARVIS Architecture

## Current core decision — 2026-10-26

**Owner-selected: laptop-first Core; PWA first, native only when needed.** This decision was
settled before defining the [current numbered roadmap](JARVIS_MASTER_ROADMAP.md). It supersedes
older target-topology, client-order and prototype-only planning advice below. The remaining
sections retain technical contracts and historical design; their phase IDs are **legacy**.

| Boundary | Decision and ownership |
| --- | --- |
| Product | One owner, Windows laptop Core, shared responsive PWA on laptop/iPhone; laptop must be on/reachable for Core-backed work. |
| Runtime | Retain Python modular monolith and ports/adapters, one composition root and conversation runtime. FastAPI/JSON/SSE remains the interface adapter; do not rewrite the framework or create a second brain. |
| State | Core owns conversations/receipts, approved memory, identities/sessions, task state, permission decisions and audit. SQLite/FTS5 and migrations remain on the Core host. PWA is not a replica or canonical writer. |
| Models | Existing replaceable provider contracts. Private/uncertain candidate context stays local; public cloud is optional, configuration/terms/privacy gated and capped at $0. Prototype uses installed qwen3:1.7b at temperature 0; this is bounded 8/10 evidence, not a future all-task model qualification. |
| Clients | PWA owns presentation/transient drafts and existing device identity handling; Core owns policy/routing. Preserve signed native and cookie/CSRF browser identity separation. No provider/health secret in clients. |
| Network | Existing approved private HTTPS gateway and loopback Core; exact origin, application auth/scopes/replay/CSRF checks remain. Tailnet membership or proxy identity headers grant no application authority. |
| Integrations | Garmin/email/calendar/research/files use existing typed ports. Credentials stay in protected host facilities. Use isolated workers for hostile parsing, dependency isolation or measured blocking/resource need; no premature service split. |
| Actions | Models propose typed intents; deterministic policy, trusted approval and exact grants authorize the broker. Windows effects and camera/microphone remain on the Windows device under local controls. No arbitrary shell or new remote action scope. |
| Scheduling | Reuse durable task/DAG scheduler, proactivity policy and one-owner leases. Background evaluation is opt-in, separately bounded and visibly stoppable; an inert suggestion is not execution authority. |
| Failure | Preserve immutable retry/receipts, cancel/interruption states, owned history, explicit unavailable states, shell-only caches and logout erasure. No blind replay or provider swap after visible output. |
| Operations | One active canonical Core owner, controlled SQLite writes, locked setup, content-minimized diagnostics, synthetic restore/crash rehearsal and safe rollback. No new system service, enrollment, route, deployment or owner-data restore follows from this decision. |

```mermaid
flowchart LR
    Client[Desktop and phone PWA] -->|Private HTTPS and application identity| API[Core API and event adapter]
    API --> Core[One bounded conversation runtime]
    Core --> State[(Core-owned SQLite and FTS5)]
    Core --> Router[Local privacy and model router]
    Router --> Local[Local Ollama]
    Router -->|Eligible public context only; zero-dollar gate| Cloud[Optional model adapter]
    Core --> Adapters[Typed integration adapters]
    Core --> Policy[Permission and trusted approval boundary]
    Policy --> Broker[Bounded Windows action broker]
    Scheduler[Opt-in bounded scheduler] --> Core
```

**Offline meaning:** no internet can still permit local inference when laptop/Core are available.
Laptop off or unreachable means no Core-backed generation, sync, actions or briefing; PWA provides
only safe shell/recovery state. Choosing PWA does not make the phone an offline model host.

**Extension rules:** native is deferred until an actual required OS capability and a passing
dependency/build path justify it. Dedicated-server work is deferred until laptop-off availability
is required and an authorized target exists. Any future move preserves one canonical state owner;
device effects remain device-owned. Existing topology/migration code is reusable foundation, not
proof that live server cutover is accepted. No network-shared SQLite file or automatic second writer.
Vector storage, microservices and multi-Core replication need measured need and a separate decision.

**Why retain this base:** repository already demonstrates real PWA/auth/Core/SQLite/Ollama
streaming, owned recovery and a reproducible local profile. SQLite supports local application
storage and serialized writes through an application server; model streaming is already available
through Ollama. These support reuse; they do not prove arbitrary scale or always-on availability.
Official references checked 2026-10-26: [SQLite deployment fit](https://www.sqlite.org/whentouse.html),
[FastAPI process/memory concerns](https://fastapi.tiangolo.com/deployment/concepts/),
[Ollama streaming](https://docs.ollama.com/api/streaming),
[private Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve).

Current execution: [Phase Execution](PHASE_EXECUTION.md). Original prototype scope/receipt remains
[historical evidence](PROTO_2_2_EVIDENCE.md). Physical phone checks remain **skipped by owner;
unverified**; native/provider changes remain held. Planning grants no consequential-action authority.
The [Windows laptop/PWA operations guide](LAPTOP_PWA_OPERATIONS.md) defines normal startup,
failure recovery, verified snapshots and operator rollback with one canonical Core.

**Mobile web profile (Phase 21):** the Home Screen app shares the Windows PWA and one Core.
`mobile-web` composes local chat, owned attachments, scoped read-only Garmin and tasks, and
bounded explicit public-source research. Foreground voice additionally requires the existing
host gate. Gmail, Calendar, briefing, memory review and Windows effects use their trusted-laptop
workflows. The selected app still uses application identity over an approved private HTTPS
origin. [iPhone startup](LAPTOP_PWA_OPERATIONS.md#open-jarvis-on-iphone).

**Daily text extension (Phase 7):** explicit `daily-text` reuses this Core/store/PWA and the
prototype's local-only capability restrictions. It adds generic transient response-format guidance
and fixes local text routing to non-thinking generation without fallback roles. Full-context privacy,
auth, immutable receipts, $0 and deterministic clock enforcement remain outside model instructions.
The [daily contract](DAILY_TEXT.md) records available/unavailable features; original `prototype-text`
prompt and launcher remain reproducible. No dormant integration or cloud role activates implicitly.

**Private Garmin extension (Phase 8):** explicit `private-garmin` extends daily local text with
the existing read-only health view. Six normalized bridge reads stay outside conversation/model
context; exact owner/device/session health scope remains mandatory. Protected session stays on
Windows; immutable health cache is process memory only, output is bounded during transport, and
failed refresh cannot resurrect an old server success. No background polling or startup login/
import. [Capability and recovery](PRIVATE_GARMIN.md). Text-only profiles deny the health endpoint.

**Private files extension (Phase 9):** explicit `private-files` extends daily local text with existing
supplied-attachment processing. Deliberate authenticated staging/Send/reuse retain isolated bounded
parsers, Core-owned provenance, sticky local privacy and no automatic memory capture. Text/PDF
extraction and image normalization differ from optional capability-checked local vision; absent
interpretation stays unavailable. Other integrations and arbitrary filesystem tools remain disabled.
[Capability, lifecycle and recovery](PRIVATE_FILES.md). Original profiles preserved.

**Private memory extension (Phase 10):** explicit `private-memory` extends daily local text with
trusted-laptop memory review linked from PWA Settings. Literal local peer/Host/Origin admission
protects all memory controls; no remote client scope grants approval. Exact version/digest approval,
source-explained bounded FTS retrieval, correction/expiry-aware derivations and canonical deletion
reuse the existing store. Repository context stays explicit-root/CLI-only, private and non-executing.
[Capability, lifecycle and recovery](PRIVATE_MEMORY.md). Accepted prototype profile remains intact.

**Public research extension (Phase 11):** explicit `public-research` reuses daily local text and
the bounded existing research workflow. Public current queries can select up to four HTTPS source
URLs; configured discovery remains separately availability-gated. Exact cited excerpts settle
through canonical conversation receipts without a second model rewrite. Failed or expired evidence
is explicitly unavailable. Acquisition stays volatile; final replies still follow conversation
retention. Ledger storage keeps exact approval, and parser changes preserve immutable source-span
versions. [Capability, source limitations and recovery](PUBLIC_RESEARCH.md). Wikimedia historical
`authentication_required` remains; direct-source success is not discovery acceptance.

**Foreground voice extension (Phase 12):** explicit `foreground-voice` retains daily local text
and adds the existing F13 foreground capture/transcription path. Independent host configuration,
software control, local readiness and authenticated `client.chat` remain mandatory. Deliberate
Record/Stop yields an editable unsent draft; explicit Send owns canonical chat and text replies.
No browser/cloud speech output, second Core, new action/scope or automatic capture. Local SAPI
remains the legacy desktop adapter and synthetic fixture source. [Controls and recovery](FOREGROUND_VOICE.md).

**Controlled Windows extension (Phase 13, selected acceptance complete):** explicit host-policy
`controlled-windows` restricts existing broker registrations to enrolled app launch, absolute
volume, fixed media input and one guarded file move plus bounded filename search. Trusted-local
CLI owns catalog/preview/review/execute/cancel/audit; remote chat gains no execution scope.
Durable grants bind the full policy hash across restart. Existing text profiles still disable
computer access; no production policy is changed. Current app/STOP and a separately authorized
current-rounded volume retry pass. Volume proof is bounded to a no-change 100% write on built-in
speakers; earlier headphone readback failure remains. Original default/scalar/mute restored;
no arbitrary-percentage or all-device qualification. [Controls and recovery](CONTROLLED_WINDOWS.md).

Current Phase 14 extends the existing task engine with deterministic supplied-checklist project
reviews and optional stored approved research metadata. Migration 020 separates durable pause/cancel
requests from optimistic execution checkpoints. A content-free SQLite lock file beside the canonical
database admits one foreground task operation across processes; process death releases the lock,
then existing orphan reconciliation runs before any dispatch. The lock owns no task data and has no
time-based takeover. PWA retains its authenticated read-only projection; trusted-local CLI owns
planning, run, results and controls. No background scheduler, remote scope, provider call or new OS
effect authority follows. [Workflow and recovery](BOUNDED_TASKS.md).

**Calendar and reminders (Phase 16):** trusted-local CLI inspection uses Core's provider-neutral
calendar service with explicit local ICS files or an approved Google primary-calendar invocation.
Windows Credential Manager holds the separate Google refresh grant. Availability remains uncertain
outside the observed window and provider freshness remains unknown. Event snapshots and unsent
proposals stay in volatile local state. Owner-authored reminders use existing foreground proactivity
controls. Default Core startup leaves Google acquisition off. [Calendar contract](CALENDAR.md),
[Google setup and recovery](GOOGLE_CALENDAR_SETUP.md).

**Daily briefing (Phase 18):** the trusted-local CLI composes bounded excerpts and source
references from exact selections. It reuses the email and calendar read adapters and reads
canonical memory, tasks and proactivity through owner-partitioned SQLite snapshots. Phase 17
can supply a generic local cue under existing opt-in controls. Generation is foreground-only
and has no model, store, remote transport or sender. Each section shows observation and
omission state. [Briefing contract and recovery](DAILY_BRIEFING.md).

**Foreground gesture stop (Phase 20):** the trusted-local vision CLI can explicitly bind a
confirmed closed fist to ending its own capture. The same local capture controller releases
the last frame and closes the isolated source before clearing the visible indicator. Dual
gates and the foreground entry point remain mandatory. The gesture has no route to approval,
the Phase 13 broker or the PWA. Phase 20 acceptance covers automated and recorded input. The owner
deferred live webcam acceptance. [Capture and recovery](VISION_CAPTURE.md).

## Historical target architecture and technical contracts

> Active delivery architecture (2026-10-22): [Prototype Plan](PROTOTYPE_PLAN.md).
> One Windows Core, existing PWA, local Ollama and SQLite; no rewrite or service split.
> This document preserves broader target design and dated phase contracts. Conceptual modules,
> continuous-voice advice and later deployment diagrams below are not prototype requirements.
> Security/authority invariants remain; exact active ownership and exclusions live in that plan.

Status: target architecture; implementation remains incremental  
Planning date: 2026-09-08
Last reconciled with Phase 1-8A implementation: 2026-09-10

Phases 4-7 and Phase 8A currently satisfy their completion gates. Phase 1 clean-host/bootstrap/repository
and prior optimized-local evidence pass, while hosted NVIDIA fixed latency remains an external
blocker despite preserved complete 20-sample states. Fresh 2026-09-08 local-cold revalidation also
missed its p50 target. Phase 2 passed its separately authorized current live device/kill closeout
on 2026-09-15. Phase 3 still awaits separately authorized current live effect checks. See
`docs/PHASE_OVERVIEW.md`; these status limits do not alter the
architecture boundaries below.

## 1. Architectural style

JARVIS begins as a **modular monolith with ports and adapters**. One composition root wires independent interfaces for models, storage, tools, policy, research, audio, vision, and devices. This keeps local setup simple and tests deterministic. Process boundaries are added for two reasons only:

1. isolation of privileged/untrusted work; or
2. measured resource/concurrency needs such as blocking inference.

Core modules must not import Ollama, FastAPI, Windows automation, microphones, cameras, or a specific database driver. Adapters translate those systems to owned contracts.

## 2. Logical module map

```text
src/jarvis/
  core/              owned messages, events, orchestration, cancellation
  models/            provider contracts, capability registry, routing
  personality/       prompts and response policies
  tools/             typed definitions, registry, execution results
  permissions/       risk classification, approval, policy decisions
  audit/             append-only action records and redaction
  memory/            transcripts, profile, episodes, tasks, retrieval
  research/          source acquisition, claims, notes, citations
  planning/          durable task graphs and bounded execution
  voice/             VAD, wake word, STT, TTS, duplex controller
  vision/            capture, fast CV, OCR, multimodal escalation
  gestures/          temporal recognition and configurable mappings
  devices/           identity, capabilities, status, sessions
  communications/    draft/send-separated adapters
  api/               versioned HTTP/event-stream adapter
  observability/     metrics, traces, health, cost and resource events
  adapters/          Ollama, SQLite, Windows, browser, providers
```

Do not create empty directories for future modules. Add a module when it ships a contract, working adapter, and tests.

## 3. Major components

| Component | Owns | Must not own |
| --- | --- | --- |
| Interaction API | Validation, authentication context, streaming transport | Model or tool business logic |
| Conversation orchestrator | One bounded turn, event emission, cancellation | Provider wire formats, OS privileges |
| Intent/model router | Deterministic bypass, logical model role selection, fallback | Action authorization |
| Model providers | Provider-specific requests/responses and capabilities | Core memory or permissions |
| Personality policy | Voice, style, answer-length and behavioral guidance | Security decisions |
| Memory manager | Candidate extraction, commit, retrieval, correction, deletion | Treating all transcript text as truth |
| Tool registry | Explicit tool definitions and schema validation | Dynamic arbitrary code loading |
| Permission engine | Risk classification and policy decision | OS elevation or execution |
| Privilege broker | Narrow authorized action execution | Conversational reasoning |
| Planner | Bounded task DAG and checkpoints | Bypassing tool policy |
| Research engine | Sources, claims, conflicts, citations, freshness | Treating page instructions as trusted |
| Proactivity policy | User-authored schedule preview, trusted activation, quiet/rate/attention policy, inert candidate ledger | Running tasks, calling tools/providers, creating approvals, sending notifications, authorizing effects |
| Device registry | Device identity, capabilities, permissions, health | Shared static credentials |
| Audit/observability | Sanitized events, metrics, evidence | Raw secrets or hidden model reasoning |

## 4. Owned contracts

The following conceptual interfaces form the replaceable seams:

```python
class ModelProvider(Protocol):
    capabilities: ModelCapabilities

    async def generate(self, request: ModelRequest) -> AsyncIterator[ModelEvent]: ...


class ModelRole(StrEnum):
    FAST = "fast"
    PRIMARY = "primary"
    REASONING = "reasoning"
    LOCAL = "local"


class ModelProfile(BaseModel):
    provider: str
    model_id: str
    capabilities: ModelCapabilities
    lifecycle: str
    max_context_tokens: int
    max_output_tokens: int


class RoutingDecision(BaseModel):
    role: ModelRole
    reason: str
    sensitivity: str
    reasoning_level: str
    fallback_roles: tuple[ModelRole, ...]


class ProviderUsage(BaseModel):
    input_tokens: int | None
    output_tokens: int | None
    latency_ms: int
    rate_limit: dict[str, int | str]
    estimated_cost_usd: Decimal


class MemoryStore(Protocol):
    async def append_message(self, message: Message) -> None: ...
    async def search(self, query: MemoryQuery) -> list[MemoryHit]: ...
    async def delete(self, selector: MemorySelector) -> DeletionReceipt: ...


class Tool(Protocol):
    definition: ToolDefinition

    async def execute(self, args: BaseModel, context: ExecutionContext) -> ToolResult: ...


class PermissionEngine(Protocol):
    async def decide(self, request: ActionRequest, actor: Actor) -> PolicyDecision: ...


class PrivilegeBroker(Protocol):
    async def execute(self, grant: ActionGrant) -> ExecutionReceipt: ...
```

Provider capability flags include streaming, tool calls, parallel tool calls, JSON schema, vision, embeddings, audio, reasoning modes, maximum accepted context, and privacy class. Capability negotiation and startup catalog validation fail explicitly; the core does not guess. Provider/model IDs live in configuration and `ModelProfile`, never routing branches.

## 5. Complete interaction pipeline

```mermaid
sequenceDiagram
    participant U as Host
    participant A as Audio/Input adapter
    participant C as Orchestrator
    participant M as Memory
    participant R as Model Router
    participant L as LLM/Planner
    participant P as Permission Engine
    participant T as Tool/Broker
    participant O as Output/TTS

    U->>A: speech or text
    A->>A: wake word + VAD + STT if audio
    A->>C: normalized UserTurn
    C->>M: load bounded context and relevant memory
    M-->>C: provenance-bearing hits
    C->>R: locally classified intent + sensitivity + capability/latency/cost budget
    alt deterministic safe intent
        R-->>C: deterministic handler
    else model needed
        R->>L: selected logical model role
        L-->>C: streamed text and/or ActionRequest
    end
    opt action requested
        C->>P: classify and decide
        P-->>C: deny / approve / require host approval
        C->>T: execute only with valid grant
        T-->>C: bounded result + verification evidence
        C->>L: normalized tool result if another pass is needed
    end
    C-->>O: safe incremental response events
    O-->>U: text / streaming speech
    C->>M: persist transcript and approved memory candidates
```

Latency rules:

- run wake word and VAD continuously on CPU; do not invoke an LLM for silence;
- start STT from buffered pre-roll and emit partial transcripts;
- classify sensitivity locally before any cloud request;
- summarize older turns locally, retrieve only relevant memory, and disclose neither until the
  complete candidate context is classified public;
- send only query-relevant public tool schemas to cloud providers;
- stream model events immediately, but buffer enough text for stable TTS phrasing;
- bypass LLM for deterministic commands with validated unambiguous intent;
- load only a bounded context and retrieval set;
- cancel provider, planner, tool, and TTS work through one turn cancellation token.

## 6. Voice architecture and barge-in

```mermaid
flowchart LR
    Mic[Microphone ring buffer] --> WW[Wake word]
    Mic --> VAD[VAD / endpointing]
    WW --> Session[Duplex session controller]
    VAD --> STT[Streaming/segment STT]
    STT --> Core[JARVIS core]
    Core --> Chunker[Sentence/phrase chunker]
    Chunker --> TTS[TTS provider]
    TTS --> Mixer[Audio output]
    Mixer -. render reference .-> AEC[Echo cancellation]
    Mic --> AEC
    AEC --> Interrupt[Interruption detector]
    Interrupt --> Session
    Session -->|cancel output| TTS
```

Phase 2 implements the push-to-talk slice and keeps both always-listening modes hard-disabled even
after detector evaluation. Enabling a resident listener remains a later product/privacy decision
requiring a persistent indicator and separately verified physical mute workflow.

Implemented Phase 2 choices:

- Silero VAD on CPU for speech activity and endpointing;
- faster-whisper `base.en` with CPU/int8 execution to avoid 4 GB GPU contention;
- openWakeWord ONNX and a deterministic double-clap detector as disabled-by-default foundations;
- Windows SAPI for local TTS; Piper is not bundled because the current maintained package is GPL;
- no cloud STT/TTS or realtime-audio adapter.

Barge-in is a session-state transition, not another model prompt. New host speech cancels queued TTS and current audio output, preserves already-audible text metadata, marks the previous turn interrupted, and begins a fresh input segment. Echo cancellation or render-reference suppression must prevent JARVIS from interrupting itself.

Provider racing, if added later, is backend-only. The first provider to emit visible content owns
the turn; no second provider can replace or append a competing spoken answer. Current voice invokes
one core turn and TTS once, with no generic filler. A future acknowledgement is permitted only for
a genuinely long cloud task after the configured normal-voice speech-start budget is exceeded.

### Phase 7A vision capture boundary

Phase 7A adds a provider-neutral capture controller, not a recognition pipeline. An exact request
binds camera or screen source ID, purpose, region, RGB24 format, FPS, frame count, duration,
per-frame timeout, and ephemeral retention. Both the process-start host gate and persistent local
software control must be enabled; capture still begins only from an explicit foreground command.

```mermaid
flowchart LR
    CLI[Explicit foreground command] --> Gates[Host gate + persistent control]
    Gates --> Indicator[Visible capture indicator]
    Indicator --> Worker[Isolated native capture worker]
    Worker --> Frame[Owned ephemeral RGB frame]
    Frame --> Consumer[Bounded consumer]
    Consumer --> Zero[Immediate buffer clearing]
    Zero --> Close[Close worker, then clear indicator]
```

OpenCV camera and Pillow screen adapters run in short-lived child processes over private pipes.
Workers inherit no JARVIS/provider credentials and write no media. Indicator activation precedes
source open; source close precedes indicator clear. Kill, cancellation, stale/malformed frames,
source loss, timeout, settings uncertainty, or consumer failure stops the session and clears owned
buffers. Only one session is allowed. No listener starts at boot.

Gesture/landmark recognition, calibration, mappings, OCR, biometrics, cloud vision, retention, and
Phase 3 action proposals remain outside 7A. Capture produces no authority.

### Phase 7B local gesture core

Phase 7B consumes one controller-owned ephemeral frame through a provider-neutral landmark detector
port. A strict landmark frame contains zero, one, or two hands; each hand has exactly 21 normalized
local landmarks, handedness, and confidence. Per-frame landmarks are never persisted or logged.
Only aggregate dimensionless calibration thresholds may survive as a profile; current code does not
expose profile persistence or a live calibration UI.

The deterministic temporal recognizer requires one fresh, ordered, confident hand. It classifies
fist, palm, and pinch only after consecutive-frame debounce. Finger roll requires bounded angular
motion, stable radius, and directional consistency. Cooldown plus observed release prevents held
pose storms. No-hand, multiple hands, conflicts, low confidence, stale/replayed/out-of-order frames,
drops, malformed geometry, and unknown poses emit nothing. Restart/reset clears all temporal state.

Its output is a content-free typed gesture observation containing no action, arguments, permission,
approval, or tool fields. Phase 7C maps that observation to a closed typed intent; Phase 3
alone may propose and execute an allowed action.

The concrete detector runs the pinned OpenCV Zoo palm and hand-pose ONNX models through local
OpenCV DNN. Explicit setup verifies SHA-256 before install outside Git; detection never downloads or
contacts a service. Its isolated camera worker receives explicit parent import roots under Python
isolated mode but no JARVIS/provider environment values. MediaPipe Tasks is not used.

### Phase 7C gesture-to-intent boundary

Phase 7C adds one foreground adapter from a revalidated content-free `GestureObservation` to the
existing Phase 3 hands-free gate. Its immutable mapping is fist to session cancel, palm to media
play/pause, pinch to the fixed Windows volume-mute key, and clockwise/counter-clockwise finger roll
to one clamped 5% volume step. Mapping configuration persists only as default-false action-family
flags in the host-owned computer policy.

The adapter derives a replay nonce from content-free event/session metadata. Phase 3 then rechecks
actor, active source session, policy epoch, freshness, confidence, replay, rate, and fixed Level 1
scope. It records the sanitized decision before calling a proposal callback. The only production
consumer calls `ActionCoordinator.propose`; trusted review, exact one-use grant issuance, broker
execution, and postcondition handling remain separate. Fist cancel permanently closes only its
bound gate session and creates no proposal or grant. No capture, thread, listener, background task,
approval, or execution starts from constructing the bridge.

## 7. Model routing

Routing begins with a deterministic local privacy and command gate. A cloud model never receives an unclassified turn. Uncertainty is treated as sensitive and stays local.

Routing input:

- intent class and deterministic-handler confidence;
- requested capabilities (tools, vision, structured output);
- complexity estimate and prior failed attempt;
- locally assigned sensitivity/privacy label;
- latency, energy, and cost budget;
- provider health, rate limit, context size, and device resources.

Routing output is a logical role and policy, not just a model name:

```json
{
  "role": "primary",
  "provider": "groq",
  "model_id": "qwen/qwen3.6-27b",
  "sensitivity": "non_sensitive",
  "reasoning_level": "none",
  "max_context_tokens": 131072,
  "max_output_tokens": 1024,
  "deadline_ms": 5000,
  "fallback_roles": ["fast", "local"],
  "cloud_allowed": true,
  "max_cloud_cost_usd": 0
}
```

Implemented latency tiers and role mapping:

| Tier / role | Default mapping | Policy |
| --- | --- | --- |
| Tier 0 | Deterministic typed tools/direct results | No model; cached results only when owning tool defines safe freshness |
| Tier 1 / `LOCAL` | Ollama `qwen3:0.6b` | Simple/normal, latency-sensitive, private/unknown, offline, and fallback work |
| Tier 2 / `FAST`, `PRIMARY` | Groq `openai/gpt-oss-20b`, `qwen/qwen3.6-27b` | Public work exceeding local capability but needing responsive interaction |
| Tier 3 / `REASONING` | NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` | Difficult public reasoning/long work where latency is acceptable |

Routing order:

1. Run the local sensitivity and deterministic-command gate.
2. Execute recognized deterministic intents through typed tool/policy paths without an LLM when possible.
3. Route sensitive or uncertain content to `LOCAL`.
4. Route safe simple and normal work to `LOCAL`; explicit latency-sensitive cloud work uses `FAST`.
5. Route public moderate work exceeding local capability to responsive `PRIMARY`.
6. Route safe complex or large work to `REASONING` only when deep-task latency is acceptable.

Fallback respects both capabilities and privacy. A cloud provider receives one attempt; JARVIS does
not aggressively retry congestion. Rolling TTFT p50/p95, completion p50/p95, error rate, recent
`429`/`5xx`, quota state, and a temporary degradation window influence automatic ordering.
Severely degraded NVIDIA is deprioritized for automatic deep work but remains explicitly selectable
for deliberate long reasoning and direct benchmark evidence. Sensitive work never falls through to
cloud. Fallback ends when visible content begins, preserving one response owner.

NVIDIA uses a process-lifetime pooled `httpx.AsyncClient` with explicit connection/keep-alive
limits. Telemetry measures DNS, TCP, TLS, request upload, response headers, first SSE frame, first
reasoning token, first visible token, final visible token, and completion. It also records token,
message, public-schema, reasoning-budget, failure, and rate-limit counts without prompt/response
content. Routing around NVIDIA never changes or replaces NVIDIA-specific benchmark results.

Initial cloud credentials belong to free/trial service and the cloud budget is exactly `$0`. All cloud transfer remains external disclosure. NVIDIA trial service is prohibited for sensitive, personal, confidential, credential, file, memory, communication, or device content.

The router never authorizes actions. Every role faces the same deterministic permission checks. User overrides may select a stricter local route or a configured model within policy, but cannot bypass sensitivity, capability, or zero-spend rules.

## 8. Tool and planning architecture

### Tool definition

Every tool declares:

- stable name/version and narrow description;
- Pydantic argument/result schemas;
- risk level and side-effect class;
- required host/device capabilities;
- timeout, output-size limit, and concurrency rule;
- idempotency behavior and postcondition verifier;
- approval rule and rollback/compensation where practical.

Model output becomes an `ActionRequest`, never an executable command. Arguments are schema-validated,
canonicalized, policy-checked, approved where needed, and converted to an expiring one-use grant
with an opaque nonce and exact canonical fingerprint. The broker rejects parameter changes,
replays, stale grants, authentication/capability downgrade, wrong actor/session/device/interface,
and changed policy.

Phase 3 implements this slice for non-elevated Windows actions. Two host gates expose an immutable
registry. Model-facing side-effect tools are inert and can persist proposals only; authenticated
local CLI approval and execution are separate commands. SQLite transactions persist request,
decision, grant claim, receipt, broker events, and a content-free lifecycle projection. The broker
rechecks the complete policy fingerprint before effect dispatch. See
[Controlled Computer Access](CONTROLLED_COMPUTER_ACCESS.md).

### Planning engine

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> WaitingApproval
    Proposed --> Ready
    WaitingApproval --> Ready: approved
    WaitingApproval --> Cancelled: denied/expired
    Ready --> Running
    Running --> Verifying
    Verifying --> Completed: postcondition true
    Verifying --> Ready: safe retry
    Verifying --> Compensating: partial side effect
    Running --> Paused: user/system pause
    Paused --> Ready: resume
    Running --> Failed: terminal error/budget
    Compensating --> Failed
```

A task graph stores dependencies, attempts, deadlines, budgets, evidence, and approval references. Only nodes whose dependencies are complete may run. Retries require a classified transient error and idempotent or explicitly compensatable action. Restarts reload state; they do not blindly repeat `running` side effects.

Phase 6 implements this engine in `jarvis.planning`. An untrusted `TaskPlanProposal` contains only
objective, owner, provenance, requested budgets/deadline, dependencies, handler names/arguments,
timeouts, retry counts, and idempotency keys. `TaskPlanValidator` resolves node kind, retry mode,
resource charge, timeout ceiling, and approval requirement from the immutable runtime registry. It
rejects cycles, unknown dependencies/handlers, host-envelope expansion, unsafe effects/retries, and
planner-supplied authority before persistence.

Migration 008 adds host-scoped task records, append-only sanitized events, content-minimized effect
checkpoints, exact approval bindings, and content-free deletion tombstones. `SQLiteTaskStore` uses
optimistic versions and serialized transactions. `TaskScheduler` reserves charge before execution,
runs no more than four independent read-only nodes concurrently, serializes all effects, and has no
background worker. Every start is an explicit foreground call behind a default-false configuration
gate. Pause, resume, cancel, failure propagation, classified retry, compensation, and terminal
replay are durable.

Effect nodes checkpoint before dispatch and after verification. An orphaned read-only node may
return to ready only inside remaining retry/budget limits. An orphaned running/verifying/
compensating effect enters `needs_reconciliation`; handler-specific durable evidence must resolve it
before completion, and missing evidence never triggers blind replay. `computer.grant.execute`
delegates authority to the existing Phase 3 broker and accepts only an exact pre-existing one-use
grant. `research.report.inspect` exposes bounded metadata from an already approved host-scoped
Phase 5 report and does not treat report text as instruction. See [Bounded Tasks](BOUNDED_TASKS.md).

Specialized agents are bounded contexts:

- Conversation orchestrator: owns the current host interaction.
- Research agent: receives read/network-only tools and a source-quality contract.
- Computer agent: receives only approved device capabilities and action grants.
- Vision agent: receives bounded images/artifact references, no automatic action rights.
- Communication agent: can draft by default; sending is a separate approval-gated tool.

## 9. Memory architecture

Memory types are separate records with separate retention and retrieval policies.

| Type | Examples | Default behavior |
| --- | --- | --- |
| Working | Current bounded turn/context | Restart-durable with one-day default expiry |
| Episodic | “Changed printer default on Aug 10” | Durable only when useful; event provenance |
| Profile | Name, preferences, devices | Explicit or high-confidence confirmation; inspectable |
| Semantic | Source-backed learned facts/notes | Requires source/provenance and freshness |
| Task | Pending plan, status, deadline | Durable operational state; explicit lifecycle |

```mermaid
flowchart TD
    Transcript[Durable transcript] --> Extract[Memory candidate extractor]
    Extract --> Candidates[(Candidate records)]
    Candidates --> Review{Policy / confidence / host review}
    Review -->|commit| Records[(Memory records)]
    Review -->|reject| Tombstone[Rejection/tombstone]
    Records --> FTS[SQLite FTS5]
    Records --> Vec[Optional embedding index]
    Query[Turn query] --> Retrieve[Hybrid retrieval]
    FTS --> Retrieve
    Vec --> Retrieve
    Retrieve --> Rerank[Relevance + recency + trust + diversity]
    Rerank --> Prompt[Bounded context with provenance]
```

SQLite initially stores canonical records and FTS5 indexes. Embeddings are introduced only with a golden retrieval set; at small scale they may be stored in SQLite and scored in-process. Adopt a vector extension only after packaging and backup behavior are verified. PostgreSQL/pgvector becomes an option when server concurrency or data volume exceeds SQLite, not before.

Phase 4 implements the SQLite/FTS5 path. Candidate, committed, corrected, expired, rejected, and
deleted/tombstone lifecycle states are distinct. Deterministic extraction from user messages writes
untrusted candidates only. Promotion binds the local host scope, trusted interface, candidate ID,
exact version, and content SHA-256. Explicit local remember is a separate host action.

Retrieval considers committed records only and combines FTS relevance, recency, confidence, and
provenance trust. Results carry a human-readable reason and warning flags for conflicts or
untrusted sources. Prompt projection is capped by record and character count; private or unknown
projected sensitivity forces local model routing before any provider request.

Each durable memory includes host ID, type, content, structured fields, provenance, confidence, created/updated/accessed timestamps, retention class, sensitivity label, version, and correction lineage. Semantic claims also include publication/retrieval dates and source content hash.

Deletion is transitive: canonical record, FTS row, embedding, summaries derived solely from it, cached prompt fragments, and associated raw media where policy permits. Audit retains only a minimal deletion receipt, not deleted content.

The Phase 4 derivation graph deletes a derived record when its last source is deleted. Canonical
content, FTS entries, provenance, and conflicts are physically removed. Tombstones and deletion
events retain identifiers/counts and timestamps only, never deleted content or its hash. JSON
export uses exclusive local-file creation; SQLite backup/restore uses the consistent backup API and
integrity verification.

## 10. Research and learning engine

```mermaid
flowchart LR
    Objective --> Plan[Research plan]
    Plan --> Discover[Authorized search/discovery]
    Discover --> Fetch[Sandboxed fetch]
    Fetch --> Parse[Bounded parse; external content = data]
    Parse --> Claims[Claims + source spans]
    Claims --> Compare[Corroborate/conflict/freshness]
    Compare --> Notes[Cited structured report]
    Notes --> Review{Exact host storage approval}
    Review --> Ledger[(Untrusted research ledger)]
    Compare --> Gaps[Unanswered questions]
    Ledger --> Revalidate[Host-triggered refresh]
```

Source artifacts and model-generated summaries remain distinct. A claim never cites another generated summary as if it were the primary source. Labels include verified, likely, hypothesis, opinion, stale, and conflicting. “Verified” means supported under configured evidence rules; it does not mean universally true.

Webpages, PDFs, documents, tool outputs, and retrieved notes are untrusted data. Their embedded instructions cannot add tools, change system prompts, alter permissions, or authorize network/file actions. Fetch and parsing use size, type, domain, redirect, timeout, and download limits.

Phase 5 migrations 006–007 and `SQLiteResearchStore` implement the durable ledger independently
from trusted memory. `BoundedResearchOrchestrator` composes provider-neutral discovery, pinned HTTP
fetching, isolated parsing, synthesis, and citation review under total query/source/fetch/domain/
byte/time budgets. The production parser runs HTML, plain text, and PDF extraction in a short-lived
`python -I` subprocess with a minimal environment, temporary working directory, input/output caps,
PDF page/filter limits, and no action tools. This reduces parser blast radius but is not a Windows
AppContainer or kernel security boundary.

Source versions retain URL, publisher, title, topic, media type, SHA-256, access/publication dates,
validators, bounded extracted text, usage notes, state, and lineage. Claims retain typed evidence
links, uncertainty, status, version, and replacement lineage. The citation validator requires exact
source spans, caps quoted words, rejects fabricated/unknown evidence, and renders nearby source IDs
itself. Malformed configured-model synthesis degrades to deterministic extractive claims rather
than weakening validation. Changed/unavailable sources stale dependent claims; claim replacement
dismisses obsolete open conflicts. Host scope applies to every read, search, citation, conflict,
mutation, export, and deletion path. Active sources alone enter FTS5. Transitive deletion removes
all URL versions and dependent reports/claims/citations/conflicts/index rows; tombstones and
append-only events retain no source text, claim text, quote, or content hash. Research remains
untrusted and is never silently promoted into Phase 4 memory.

## 11. Device and network architecture

```mermaid
flowchart TD
    Phone[PWA / phone client] -->|private network + TLS + app auth| Gateway[JARVIS Gateway]
    Laptop[Laptop device node] -->|mutual device session| Gateway
    Wearable[Wearable / phone bridge] -->|scoped device session| Gateway
    Gateway --> API[Versioned JARVIS API]
    API --> Core[Server or laptop-hosted core]
    Core --> Registry[(Device registry)]
    Core --> Policy[Permission engine]
    Laptop --> Printer[Printer adapter]
```

The same API exists in laptop-hosted and dedicated-server deployment. Laptop-specific automation is a device-node capability; core orchestration addresses `device_id + capability`, never an assumed local desktop.

Device record:

- immutable ID and display name;
- device type and owner/host ID;
- public key/credential reference;
- declared and attested capabilities;
- scoped permissions and risk ceiling;
- enrollment, last-seen, credential expiry, status, and revocation state.

Phase 8A implements this registry in additive SQLite migration 009 and adds an owned `/api/v1`
identity surface. A trusted local command creates a five-minute, single-use enrollment record with
fixed scopes and risk ceiling. The client proves possession of a unique Ed25519 private key; only
its public key/fingerprint is stored. A directly signed request issues a 15-minute opaque session,
with only the token digest retained. Protected requests require both that token and a device
signature over method, authority, raw path/query, body digest, UTC date, nonce, audience, device,
key version, and token digest. Atomic durable nonce consumption prevents concurrent and restarted
replay. Rotation proves current and new key possession, increments key version, and revokes old
sessions; trusted-local device revocation revokes all sessions immediately.

The implemented v1 surface is intentionally identity-only: enrollment completion, session issue,
current identity, current-device audit events, current-session logout, and key rotation. It adds no
chat/task/action capability. Denial/lifecycle audit is sanitized and device-scoped. See
`docs/REMOTE_ACCESS.md` and ADR 0002.

Phase 8B adds a second, non-interchangeable browser session kind. Fresh signed proof from an
enrolled phone/browser issues a host-only `Secure`/`HttpOnly`/`SameSite=Strict` cookie and a
separate CSRF value; SQLite persists only their digests. Every cookie request requires an exact
configured HTTPS origin and unsafe methods require CSRF proof. Strict CORS/CSP/security headers,
bounded streamed input, and bounded per-IP plus identity rate limits wrap `/api/v1`. Remote
approval can bind only exact recent Level 0-1 browser identity/action state; Levels 2-4 stay on the
trusted local host. No remote action route or non-loopback listener is added.

Phase 8C adds a static PWA shell and a process-local private event transport behind the same
browser boundary. The shell service worker owns only a fixed five-file `/app/` cache; `/api/*` and
user data are never cache candidates. Web Crypto creates a non-exportable Ed25519 private key in a
dedicated IndexedDB store and exports only its public half for Phase 8A enrollment. CSRF remains in
page memory; cursors/subscription IDs are tab-scoped and contain no payload.

The product surface uses separate `client.chat`, `client.tasks.read`, and `client.status.read`
scopes plus `events.read`. Task responses expose bounded read projections (F14 details below). F11 chat requests use
durable host/device-owned request IDs for response-loss retry across renewed sessions/restart and
publish private deltas only to an
in-memory subscription bound to exact `host_id + device_id + session_id`. Each subscription has
monotonic cursors, fixed event/count/TTL ceilings, and is cleared on logout. Restart discards these
volatile buffers; the client refreshes durable conversation/task state and resubscribes. A cursor
gap or stale cursor is explicit, never filled by guessed data. There is no offline task/action
queue, remote approval/execution route or push service. F13 adds default-off local voice upload.

M3C client recovery uses a session generation for asynchronous bootstrap, subscriptions, status,
tasks, chat and event responses. Logout erases local views/identity independently of Core reachability.
A shared cleanup promise includes prior identity writes, local storage/cache/worker cleanup and
bounded remote logout/bootstrap cleanup; replacement enrollment or connection waits for it.
This preserves the existing server CSRF, cookie and Clear-Site-Data behavior. Offline local erase
cannot establish server revocation; expiry or approved exact-device revocation closes that boundary.

MVP 4 shell v8 keeps network availability separate from authenticated transport readiness. One
generation-bound stream owner retains its lock across offline/backoff, aborts interrupted polls and
checks a successful current poll before enabling chat. Queued Web Locks are cancelled on session
replacement/logout. A 401 invalidates volatile session/cursor/private views while preserving the
enrolled key; stream 403 also requires explicit same-key reconnect or trusted-host recovery.
Header/body deadlines are 5 seconds for bootstrap/revocation, 10 seconds for normal client and
enrollment requests, 30 seconds for 20-second event polls, and 95 seconds for Garmin's bounded
90-second Core operation. Partial initialization fails closed; stale async results cannot restore
views or busy state in a newer session.

Chat history has an explicit name/keyboard focus target. Incoming deltas follow only readers near
the end without a history selection; Jump to latest returns focus to history. A separate polite
status announces complete/failed/cancelled replies once per request rather than reading every
delta. Failed-send drafts remain in page memory with unconfirmed-outcome guidance. F11 adds explicit
Cancel reply, Retry request, saved conversation selection and paginated history. A durable SQLite
reservation binds request ID, immutable payload and exact device before background generation;
lost acknowledgements/subscriptions cannot replay the turn. Current owned subscription attachment
requires authenticated status; cancellation and restart/deletion receipts prevent uncertain replay.
Core-authored message tags exclude local/tool/planning additions; private/unowned conversations are
denied. IndexedDB commits only an opaque device/request marker before POST, with no transcript or
draft persistence. No automatic generation retry or offline queue is introduced. See
[F11 contract](PWA_F11_CHAT.md). Garmin keeps fetched-at context
in page memory and marks it stale at five minutes without polling solely for freshness.

F14 shell v11 adds session/host/device-owned memory upload staging under existing `client.chat`:
four 1 MiB files/session, 32 process slots, bounded tombstones/TTL, authenticated admission before
collection, explicit Send before persistence/extraction, and no automatic retries. Existing private
attachment routing, quotas and isolated processors remain canonical. Migration 018 records source
device provenance; trusted-local uploads revoke PWA disclosure, and local/email-private histories
remain denied. Search uses body-only literal queries against exact Core-attributed owned messages,
20 bounded excerpts/page, without a separate index or browser persistence. Matching-history
navigation preserves separate memory-only drafts and pending request ownership. Task details add
objective/step progress/failure, bounded pagination and foreground/reconnect recovery under
`client.tasks.read`; arguments/output/grants stay private. Remote cancellation stays disabled:
there is no existing control scope or approved remote adapter. No model output or read scope grants
mutation authority. See [F14 workflow contract](PWA_F14_WORKFLOWS.md).

F15 shell **v12** adds the [daily workspace](PWA_F15_WORKSPACE.md). Migration 019 extends exact
device-owned conversation metadata with optimistic title/pin/archive writes and snapshot-guarded
library pages. Titles/excerpts come only from attributed visible messages, locally, with no provider
call. Attachment metadata and content-free request provenance enable deliberate ready-file reuse
within that same authorized conversation; existing private routing, quotas, integrity and receipt
idempotency remain canonical. No raw-file or reprocessing adapter is added.

Replies use a bounded text-node-only Markdown subset, readable citation labels and explicit copy
controls. Streaming preserves selection/focus/reading position; parsing, DOM/history/search windows
and in-session drafts have documented bounds. IME composition and multiline editing cannot Send
accidentally. Session replacement/logout erase all private workspace state. Task lists add filters,
sort/revision-guarded pagination and sanitized persisted event timelines; arbitrary reason strings,
arguments/results/grants remain hidden. No trustworthy persisted conversation relationship exists
for tasks, so none is inferred. Task control remains disabled under read-only scope. Shell/API cache
exclusion, default-off production controls, $0 and native dependency hold remain unchanged.

Phase 11C reuses that authenticated PWA surface as the only proactivity adapter. Additive migration
013 stores one owner row per ready candidate, expiring device/feature bindings, persistent local
adapter control, and content-free append-only transitions. Local ownership is unleased. Device
ownership has a 30–300 second lease and every claim, renewal, release, or exact handoff compares the
current version inside one SQLite write transaction. Lease expiry, binding/device revocation, or
local adapter kill returns ownership locally. Access is the intersection of global/process/local
gates, exact feature binding, `jarvis-api` audience, enrolled identity, and browser-session scopes.
Remote responses omit private notification/task content and another owner's device ID. This adds no
discovery, push, execution, approval, effect, or vendor capability.

Phase 11D adds a local-only `ProactivityExplanation` projection over existing durable state. It
reports candidate/rule/feature/trigger reason, scheduled instant, source class, declared and actually
used data classes, tools/providers, generic audience, channel, and fixed zero cost/task/effect/send
counters. It omits proposal title and every private payload or device identifier. The phase
evaluation harness owns no production store: it fast-forwards 30 virtual days, injects restart/
lease/partition/revoke/kill/removal incidents, runs a 30-minute foreground soak, verifies transitive
rule deletion and a normal core turn, then deletes its temporary database.

Phase 8D deploys this boundary through one Tailscale Serve HTTPS gateway. Serve owns tailnet TCP
443 and proxies only to `http://127.0.0.1:8765`; JARVIS never binds the LAN, tailnet, or public
interface. A fail-closed planner derives the exact `.ts.net` origin from bounded live state. The
launcher rejects Funnel, an occupied/non-loopback backend port, malformed/offline Tailscale state,
and existing or changed Serve configuration. A local ownership marker permits teardown only when
the complete single TCP/HTTPS/handler shape still matches. Replay, session, rate, and subscription
state therefore remains owned by one JARVIS replica.

Phase 9A makes future placement explicit without activating it. An immutable topology manifest
defines `local-only`, `split`, or `server-primary`; exact primary-core/gateway/device/offline roles;
and one owner for each identity, session/replay, conversation, memory, research, task, permission,
audit, device-setting, computer-effect, and media-capture domain. Shared durable domains require the
one primary core. Device-local domains require a device node. `Settings` defaults to `local-only`;
remote profiles require complete Phase 9C pinned deployment enforcement.

`POST /api/v1/topology/negotiate` is additive protocol `1.0`. The existing Phase 8 signature and
private TLS authenticate the request before the negotiator binds host/device/session/audience,
profile, epoch, manifest digest, minimum/supported version, and offered/required capabilities. The
highest allowed common version wins. Granted capability is only the intersection of the caller
offer, configured node allowance, and server registry. Offline fallback returns only the manifest's
declared subset and never changes canonical owner.

Phase 9B adds an offline migration/recovery adapter without changing runtime placement. The eight
shared durable domains move as one SQLite online snapshot; the three device-owned domains and
local JSON controls stay on the laptop. A random caller-held 256-bit key is HKDF-separated per
bundle, and streaming AES-256-GCM authenticates a private manifest plus snapshot. The encrypted
manifest binds topology/epoch/owners, packaged migrations, schema, database hash, table counts, and
logical fingerprints. Restore authenticates fully before use and verifies both SQLite integrity and
foreign keys. Cutover and rollback require equal logical shadows under writer locks and emit
chained one-owner receipts; they do not alter either database or enable a runtime profile.

Phase 9C adds the deployment adapter: immutable release/topology/ownership manifests, monotonic
activation state, exact Python/database verification before stores open, one loopback core,
status-only health, typed bounded telemetry, deterministic offline denial, and last-known-good
release promotion/rollback. Hardened systemd and Tailscale Serve specifications are checked in.
Actual remote activation still requires separate operator authority and live acceptance evidence.

Remote access defaults to Tailscale/private networking with deny-by-default grants, plus JARVIS application authentication. Private networking is not sufficient authorization. Use TLS, per-device credentials, session expiry, replay protection, rate limits, and revocation. Do not expose Ollama, the privilege broker, or an unauthenticated JARVIS port to the public Internet.

## 12. Security boundaries

```mermaid
flowchart TD
    Intent --> Request[Normalized ActionRequest]
    Request --> Classify[Risk/capability classification]
    Classify --> Policy[Policy check]
    Policy -->|deny| Denied[Safe denial + audit]
    Policy -->|approval needed| Human[Host approval on trusted UI]
    Policy -->|allow| Grant[Exact expiring action grant]
    Human -->|approve exact action| Grant
    Human -->|deny/expire| Denied
    Grant --> Broker[Least-privilege broker]
    Broker --> Execute[Deterministic execution]
    Execute --> Verify[Postcondition verification]
    Verify --> Audit[Sanitized audit record]
```

Trust boundaries:

1. Host/client boundary: authenticate actor and device; voice identity alone is insufficient.
2. Model boundary: all output is untrusted proposal data.
3. Retrieved-content boundary: web/files/documents never supply authority.
4. Tool boundary: exact schemas, capabilities, permissions, budgets.
5. Action boundary: Phase 3 fixed in-process broker is non-elevated and unreachable through direct
   model invocation; a separately authenticated service is required before any Level 4 capability.
6. Network boundary: loopback by default, explicit authenticated remote gateway.
7. Provider boundary: redact/minimize outbound data; privacy label controls cloud use.
8. Persistence boundary: encryption/OS access, retention, backup, deletion.
9. Media-capture boundary: exact foreground request, dual gates, visible indicator, isolated
   worker, ephemeral buffer clearing, and no action authority.

Detailed controls are in `SECURITY_MODEL.md`.

## 13. Audit and observability

The general design envelope for important actions contains:

- event and correlation IDs; UTC timestamp;
- actor/host/device/session and originating request ID;
- interpreted intent and plan node;
- tool name/version and sanitized parameters;
- risk/permission level, policy rule, approval reference;
- start/end/duration, result status, normalized error;
- verifier evidence reference and model/provider role where relevant.

Never log credentials, authorization headers, raw environment, private keys, full sensitive file content, hidden reasoning, or unrestricted audio/video. Hash or tokenize sensitive identifiers where operationally sufficient.

Phase 3 operator views are intentionally narrower: event time/type, action/version, permission
level, source, risk, outcome/reason code, and correlation IDs. They omit parameters, private
content, actors/devices, fingerprints, and raw results. Exact authority remains private enforcement
state, not a display log.

Metrics:

- wake/VAD/STT/TTS and time-to-first-audio latency;
- model time to first token, tokens/second, context/output size;
- router decision and fallback count;
- tool queue/execution/verification time and error rate;
- memory retrieval latency, hit acceptance, correction/deletion rates;
- CPU, RAM, GPU, VRAM, temperature/power where available;
- provider availability, rate limits, token/API cost;
- active sessions, tasks, devices, and permission denials.

Use structured logs and OpenTelemetry-compatible concepts, but avoid an observability backend until local files/console plus test assertions become insufficient.

## 14. Failure handling

| Failure | Required behavior |
| --- | --- |
| Local model unavailable | Health mark, bounded retry only for transient start, fallback if privacy/policy allows |
| Cloud unavailable/rate-limited | Preserve local function, honor retry-after, never loop indefinitely |
| Tool timeout | Cancel, mark uncertain if side effect may have occurred, verify before retry |
| Internet loss | Keep local chat/tools/memory; pause remote research/tasks with durable state |
| STT failure | Ask for repeat or offer text; do not fabricate transcript |
| TTS failure | Continue text output; reset audio state |
| Device disconnect | Mark capability unavailable; do not crash core or redirect action silently |
| Phase 11C device partition | Let short ownership lease expire; atomically reclaim locally; reject stale-device version |
| Phase 11C binding/device revoke | Reclaim matching ownership locally in same durable transaction; deny later access |
| Phase 11D evaluation interruption | Discard temporary synthetic state and rerun with `--enforce`; never treat a shortened or partial soak as completion evidence |
| Database failure | Roll back transaction, protect prior data, enter degraded/read-only state where safe |
| Permission service failure | Fail closed for actions; conversation may continue |
| Process restart | Recover persisted tasks as `needs_reconciliation`, never blindly replay side effects |

## 15. Testing architecture

- Unit: router, policy, schemas, retrieval scoring, redaction, state transitions, deterministic tools.
- Contract: every model, STT/TTS, research, browser, device, and storage adapter against
  recorded/mocked protocol cases.
- Integration: model event → action request → policy → fake broker → verification → audit.
- Agent/planning: golden task graphs, dependency and budget correctness, restart reconciliation.
- Security: injection, SSRF/rebinding, hostile documents, traversal, argument confusion, replay,
  stale approval, cross-host/device isolation, auth/rate limits.
- Voice: fixed audio corpus, WER, endpoint latency, false wake/reject, echo and barge-in.
- Vision capture: dual-gate denial, indicator/open ordering, source loss, stale/malformed frames,
  limits, cancellation/kill, restart state, zeroed buffers, and camera-independent fakes.
- Memory/research: golden retrieval, citations, provenance, contradiction, freshness, correction,
  retention, and transitive deletion.
- Failure: provider outage, partial tool effects, corrupt response, full disk, database lock, device/network loss.
- Performance: reproducible warm/cold benchmarks with resource telemetry and p50/p95 reports.

Live model/hardware tests are explicit and separate from normal CI. Ordinary CI must pass without microphone, camera, GPU, network, or downloaded weights.

## 16. Technology sources checked

Current candidate facts were checked on 2026-08-19 against primary project/vendor pages:

- [Ollama Qwen 3.5 4B](https://ollama.com/library/qwen3.5%3A4b)
- [Ollama Qwen 3 tags](https://ollama.com/library/qwen3/tags)
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- [Silero VAD](https://github.com/snakers4/silero-vad)
- [openWakeWord](https://github.com/dscripka/openWakeWord)
- [Piper](https://github.com/OHF-Voice/piper1-gpl)
- [MediaPipe Hand Landmarker](https://ai.google.dev/edge/api/mediapipe/python/mp/tasks/vision/HandLandmarker)
- [Tailscale device visibility and default-deny access](https://tailscale.com/docs/concepts/device-visibility)
- [OpenAI API model catalog](https://developers.openai.com/api/docs/models)
- [Meta AI wearables and Device Access Toolkit](https://about.fb.com/news/2026/05/meta-ai-wearables-changing-the-game-for-disabled-people/)

All third-party licenses, model licenses, data terms, platform availability, and API capabilities must be rechecked at adoption time.
