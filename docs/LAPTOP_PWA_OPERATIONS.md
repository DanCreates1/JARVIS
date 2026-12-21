# Windows laptop and PWA operations

JARVIS runs one Core on the Windows laptop. It owns the SQLite store, model routing, browser
sessions, tasks, permissions and audit. The PWA connects to the existing approved private HTTPS
origin. With the laptop off or unreachable, the cached shell provides connection and recovery
controls. Chat, sync, Windows effects and briefing require Core. With internet unavailable, Core
can still use the installed local model and durable local state.

## Open JARVIS on iPhone

From the repository root on Windows, use the `mobile-web` profile for the integrated Home Screen
app. Install the locked Core and Garmin dependencies as applicable, keep the installed
`qwen3:1.7b` model available in Ollama, and stop any running Core normally. Keep the original state
directory and exact approved HTTPS origin. The phone's Tailscale identity needs TCP 443 access
to the Windows host, and JARVIS needs the enrolled browser key for that origin.
[Windows setup](setup-windows.md) · [Private HTTPS setup](PHASE_8D_DEPLOYMENT.md).

For a host whose private grant and Certificate Transparency disclosure have already been reviewed,
start the private gateway and loopback Core in one foreground command. Run `Preflight` first
to see the planned origin and route without changing them.

```powershell
./scripts/phase8d-private.ps1 -Action Preflight -MobileWeb
./scripts/phase8d-private.ps1 -Action Run -MobileWeb `
  -AcknowledgeCertificateTransparency -AcknowledgePrivateGrant
```

Add `-WithVoice` to `Run` after setting up the local speech model and enabling the existing host
voice controls. The script installs the locked voice extra when selected. If an independently
managed approved Serve route already exists, leave that route in place. Use the loopback module
commands below with `JARVIS_RUNTIME_PROFILE=mobile-web` and the existing trusted origin in your
configuration. Use `uv run --locked --extra voice` and set `JARVIS_PWA_VOICE_ENABLED=true` for
an already enabled voice setup. [Voice controls](FOREGROUND_VOICE.md).

On the iPhone, open the private `/app/` link in Safari. Use **Share → Add to Home Screen**,
turn on **Open as Web App**, and tap **Add**. Open the JARVIS icon. The Windows host must
be on and reachable for chat. [Apple's Home Screen instructions](https://support.apple.com/guide/iphone/open-as-web-app-iphea86e5236/ios).

Enroll from **Settings** inside the Home Screen app when setting it up for the first time.
It has separate storage for the JARVIS device key. Once enrolled, use
**Settings → Connect existing device** to reconnect from the Home Screen app.
[WebKit's Home Screen storage behavior](https://webkit.org/blog/14787/webkit-features-in-safari-17-2/#web-apps).

| In the phone app | How it works |
| --- | --- |
| Chat and history | Local replies, saved conversations, search, cancel and retry. Connect the enrolled device and wait for live history. |
| Files | Select a text file, PDF or supported image, review the preview and send explicitly. Image interpretation requires a configured local model. |
| Dictation | With voice enabled, tap Record and Stop, then review or edit the local transcript before sending. Type when voice is unavailable. |
| Garmin | Open Garmin and use **Refresh Garmin**. Core needs the protected saved session and the device's existing `client.health.read` scope. |
| Public research | Start a fresh conversation with `Research` and include up to four public HTTPS source URLs. Core returns sourced excerpts or an unavailable response. |
| Tasks | View status and progress. Use the trusted laptop for task controls. |

Use the existing trusted-laptop tools for memory review, Windows effects, Gmail, Calendar,
reminders, briefing and worker controls. Their configured providers and approvals still apply.

## Start and diagnose

1. In the intended checkout, run `uv lock --check` and `uv sync --locked --link-mode copy`. See
   [Windows setup](setup-windows.md) for Python, the Garmin sidecar and optional dependencies.
2. Check `ollama list` for `qwen3:1.7b`. If it is absent, the explicit setup command is
   `./scripts/setup-model.ps1 -Model 'qwen3:1.7b'`. The launchers and runtime never download it.
3. Identify any existing Core using the configured port and store. Stop that foreground Core
   normally before launching another writer. Keep the same approved origin, listener and
   configured state directory. Use the profile that supplies the capability you need.
4. Run the launcher with `doctor` first. Review local storage, model availability and profile.
   Keep raw diagnostic output private. Start the launcher normally, open `/app/` at the existing
   approved origin, and use **Settings → Connect existing device**. Wait for live connection and
   history readiness before sending.

Daily text example. Use `rtk proxy` where authorized and available. The module form is also
available on Windows hosts where the RTK executable is unavailable.

```powershell
$env:JARVIS_RUNTIME_PROFILE = 'daily-text'
$env:JARVIS_OLLAMA_MODEL = 'qwen3:1.7b'
uv run --locked python -m jarvis doctor
uv run --locked python -m jarvis serve
```

| Selection | Supported scope and availability |
| --- | --- |
| `mobile-web` | Integrated private iPhone web app described above. One loopback Core with local-only inference, scoped Garmin and tasks, owned files, and explicit public sources. |
| `prototype-text`, `daily-text` | Explicit local-only text, clock and device-owned history. `prototype-text` remains the regression profile. [Prototype](PROTOTYPE_TEXT_RUNBOOK.md), [daily text](DAILY_TEXT.md). |
| `private-garmin` | Explicit read-only refresh requires the protected saved session and existing health-scoped browser identity. Missing or denied sources remain unavailable. [Garmin](PRIVATE_GARMIN.md). |
| `private-files`, `private-memory` | Deliberate owned attachments or trusted-laptop memory review, respectively. Image interpretation depends on a qualified local model. [Files](PRIVATE_FILES.md), [memory](PRIVATE_MEMORY.md). |
| `public-research` | Explicit public HTTPS excerpts depend on the selected source. Wikimedia discovery retains its authentication limitation. [Research](PUBLIC_RESEARCH.md). |
| `foreground-voice` | Local speech input requires the voice extra, installed speech model, host controls and browser consent. Typed chat remains available when speech fails. [Voice](FOREGROUND_VOICE.md). |
| Trusted-laptop actions and projects | Exact approval for scoped Windows effects, bounded project execution and local task controls. PWA task monitoring is read-only. [Windows controls](CONTROLLED_WINDOWS.md), [tasks](BOUNDED_TASKS.md). |
| Trusted-laptop email, calendar and briefing | Select exact local exports or separately authorized protected reads. Proposals stay local and unsent. Briefing reports unavailable and unselected sources explicitly. [Email](EMAIL.md), [calendar](CALENDAR.md), [briefing](DAILY_BRIEFING.md). |
| Background suggestions | An explicitly configured local worker can create bounded inbox cues. Provider reads, execution and external delivery have separate authority. [Worker](BACKGROUND_PROACTIVITY.md). |

## Recover the session or a request

| Symptom | Action |
| --- | --- |
| Core unreachable or laptop unavailable | Restore laptop power and connectivity, check the configured listener and run the selected launcher. Reconnect with the retained browser identity. |
| Model unavailable | Verify Ollama and the selected installed model. Use the same local profile and check the prior receipt before retrying. |
| Session expired or access denied | Reconnect with the existing key. If denied, follow the [trusted-host recovery](REMOTE_ACCESS.md). |
| Lost acknowledgement | Reconnect and use **Retry request** for the same turn. The immutable receipt determines its outcome. |
| Core stopped mid-request | Restart the same profile/store and inspect the receipt and history. Interrupted chat and uncertain task effects require review before starting work again. |
| Browser state must be erased | Use **Settings → Logout and erase this device**. Offline erase clears browser state. Server revocation requires online confirmation, expiry or approved exact-device revocation. Core data follows its own retention controls. |

Handle optional failures at their source. A public source failure stays uncited and unavailable.
For private data or missing permission, use the setup contract for that feature and keep the existing
authorization checks in force. A read, reconnect or proposal does not grant approval for an effect.

## Back up, restore and roll back

Keep the exact reviewed source commit and lock alongside the operational record. For a laptop
snapshot, `uv run --locked python -m jarvis remote backup <new-private-path-to-snapshot.db>` uses
SQLite's online backup API and checks database integrity and foreign keys. The command returns a
digest and refuses an existing destination. The snapshot contains private data, including durable
identity/session and permission state. Use an access-controlled encrypted volume for snapshots and
recovery directories. Avoid ordinary file copies of a running SQLite store.

Use [encrypted bundle rehearsal](PHASE_9B_MIGRATION.md) for authenticated bundles and its matching
topology manifest and separate key. The manifest describes the migration fixture and grants no
runtime activation. Keys, bundles, raw snapshots and identity-bearing receipts stay private. The
database snapshot excludes host control files, OS credential stores, browser keys and model
weights. Handle those through their existing lifecycle and recovery procedures.

1. Record the last verified snapshot and match its schema to the source revision. Restore into a
   new private directory. Verify the expected digest, SQLite integrity and foreign keys. When the
   source is the same snapshot generation, use `remote migration shadow <source> <restored>` to
   compare logical state. For a startup rehearsal, use a disposable synthetic snapshot, reviewed
   revision, a fresh state directory and a separate loopback port.
2. For application rollback, stop Core normally and start the last verified source revision with
   that revision's locked environment. Reuse a database only when its migrations are compatible.
   Otherwise validate the pre-upgrade snapshot separately. Keep the original store intact and
   identify which later writes a snapshot recovery would omit. Owner-data cutover requires an
   explicit decision. Only one canonical Core or worker can act on the selected state.
3. On recovery, verify profile, store, scope and current history before submitting a new turn.
   Check whether device/session/grant state changed since the snapshot. Use the existing approved
   expiry and revocation controls before re-exposing a restored identity-bearing store.
   Inspect uncertain task effects before taking any further action.

Actual recovery time depends on setup, snapshot size and key availability. The legacy encrypted
bundle contract defines a 15-minute operator target once service is stopped and the required inputs
are ready. Source and rollback comparisons establish snapshot state. Writes after that snapshot
need separate reconciliation.

## Maintenance policy

- Before upgrading, record the last verified commit, lock and verified backup. Review dependency
  changes and audit the base, optional voice/vision and Garmin environments where applicable.
  Follow [release verification](PHASE_EXECUTION.md#verification-and-release) and check current
  Windows CI on the exact commit. Rehearse recovery with synthetic state after changes to
  migrations, auth, PWA cache or startup.
- Keep snapshots only under the owner’s retention policy. Database backups remain private and
  may still contain records removed from the live store. Use the application's exact deletion or
  revocation workflow and address backup retention separately when authorized.
- Preserve the existing loopback/private HTTPS boundary, exact auth and $0 cost cap. Keep
  lifecycle receipts and content-free aggregate diagnostics. Keep tokens, transcripts, raw source
  exports, browser identities, models and runtime logs out of Git.
- Manual phone checks are **skipped by owner; unverified**. The native dependency publication
  hold remains. The [master roadmap](JARVIS_MASTER_ROADMAP.md) owns delivery status.
