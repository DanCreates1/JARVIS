# Phase 21 — iPhone web app

- Current status: `blocked-external` for live phone access and Garmin data
- Updated: 2026-12-21
- Namespace: current numbered roadmap
- Last verified milestone: integrated `mobile-web` sources pass the Windows release suite

## Objective and scope

On 2026-12-21 the owner requested the integrated iPhone Home Screen web app. Treat this as
Phase 21's current delivery scope. The native qualification record below remains historical
evidence with Xcode compilation pending and its publication hold intact.

- [x] One opt-in Core profile serves local chat, owned files, foreground voice, read-only Garmin,
  read-only task status and explicitly selected public sources together. Retain each existing
  scope, host control and private-data boundary. Email, calendar, briefing and state-changing
  Windows actions retain the trusted-laptop workflows documented in Phase 19.
- [x] Authenticate synthetic browser sessions, cover independent feature availability and denial,
  and verify narrow and wide shell reflow, cache versioning and legacy profile behavior.
- [x] Run Phase Execution's locked checks with base, voice/vision and Garmin audits. Review the
  exact source proposed for publication. Record phone checks as **skipped by owner; unverified**.
- [x] Document normal startup and unavailable states. Verify existing private-route status without
  changing access policy or device enrollment.

## Verification

Baseline `1e48af5`. The focused suite passed 209 tests. Edge passed 25 combined profile checks,
72 standard checks and nine prototype checks. The collapsed history controls keep the composer
in the first 390×844 viewport and are reachable from the keyboard. In the mobile profile, two real public
acquisitions through authenticated local HTTPS passed citation, unavailable discovery, immutable replay, restart and erase checks
with zero model calls and zero persisted research rows. Transport delivered 10,000 events across
100 reconnects with zero gaps, duplicates or cross-session delivery (0.1402 ms p95, 0.715 MiB RSS
growth, 144,099 shell bytes). Disposable `doctor` found the installed local chat model. The
real `mobile-web` chat harness passed seven groups including enrollment, streaming, history,
one immutable replay receipt with two durable messages, cancel, restart, offline and erase.
The ten frozen text prompts ran as functional samples. No new manual usefulness rating was assigned.

The foreground voice reference passed using the existing isolated `base.en` model and synthetic
SAPI audio, with 875 ms transcription and one local chat model call. The default speech cache
was empty. It now contains a byte-verified copy of that model. The runtime's voice controls
remain independently configured. The locked wheel contained all eight expected shell assets.
The isolated files reference passed six real browser/Core groups, including three grounded
answers, same-conversation reuse, restart and cleanup. No memory candidate was promoted.

The full Windows suite passed 2,398 tests with three existing skips, one existing Starlette
test-client warning, and 87.12% branch-aware coverage against the 85% floor. Locked Core/Garmin
sync, Ruff format/lint, mypy, Node lifecycle/worklet (175), strict base/voice/vision/Garmin audits,
and the Gitleaks history scan passed. RTK was unavailable, so the allowed gate programs ran directly.

## Live availability and resumption

Tailscale private-route preflight passed on Windows. The current node was created after the
historical approved deployment and has no tags. The prior tagged-node grant does not establish
access policy for it. Status showed no Serve route, no Funnel route and no Core listener. The
launch command is documented in the [iPhone operations guide](../../LAPTOP_PWA_OPERATIONS.md#open-jarvis-on-iphone).
Use it when the intended TCP 443 private grant and hostname disclosure have been reviewed for
the current node. Connect the existing browser identity or use the existing enrollment procedure
under its authority.

The bounded Garmin Core check returned unavailable. The locked bridge imports succeeded and its
protected store had no saved session. Live Garmin requires a previously selected local session
source or a separately authorized login and an existing approved device health scope.
The web profile's connector and denial paths passed synthetic tests. No health values or
credentials were retained in acceptance evidence.

Physical phone checks are **skipped by owner; unverified**. Keep the native dependency
publication hold. Native build/Xcode evidence remains below. The primary release count stays 19/19.

Readiness estimate counts eight local delivery groups (package, chat/auth/recovery, files,
dictation, scoped Garmin behavior, read-only tasks, public research and release checks) and two
live setup groups (approved private route and protected Garmin session). Physical acceptance
is tracked separately.

## Prior native qualification

- Status: `deferred`
- Started / updated: 2026-12-05 / 2026-12-19
- Namespace: current numbered roadmap
- Recommended Codex model / reasoning: `gpt-6-astra` / `xhigh`, `ultra` for authority decisions
- Last verified milestone / next action: iOS target confirmed and held dependency audit refreshed / iPhone use follows the web app setup

On 2026-12-19 the owner selected the Windows-hosted Home Screen web app for iPhone use.
Native qualification is deferred. The evidence and any future build prerequisites below are
preserved. [Phone setup](../../LAPTOP_PWA_OPERATIONS.md#open-jarvis-on-iphone).

## Objective and scope

Evaluate the existing native client for a required OS capability that the PWA cannot provide.
Reuse the M1 shell, M2 signed identity and existing versioned Core interfaces. The owner selected
Phase 21 for work on 2026-12-05 and confirmed iPhone as the sole phone platform on 2026-12-19.
Qualification covers the existing native enrollment credential storage. The iOS adapter requests
the unlocked, device-only Keychain class. The PWA stores a non-extractable browser key in IndexedDB.
The iOS build scope covers the native Keychain configuration and signed Core recovery.

## Baseline and preservation

- Working branch `main` at `8f2cc60`, clean and aligned with the local upstream tracking ref.
- Expo SDK 57 native shell. Chat and Garmin are placeholder screens. The connection surface covers
  ticket import, secure identity storage, signed status, logout, erase and key rotation.
- Historical physical Expo Go observations belong to the M1/M2 records. The native dependency
  publication hold and the existing laptop-first, PWA-first architecture apply.

## Acceptance checklist

- [x] Define the iOS Keychain enrollment credential, the PWA storage boundary and the iOS build
  acceptance cases.
- [ ] Verify locked install, formatting, lint, TypeScript, Jest and coverage (80% branches,
  90% functions, lines and statements), Expo Doctor, licenses and zero high/critical production
  advisories. Export both Android and iOS bundles. The isolated SDK 58 candidate passed. The
  published SDK 57 lock still fails the dependency gates.
- [x] Recheck the existing signed Core contract and failure/recovery coverage with synthetic data,
  including origin binding, scope denial, expiry, revocation, replay and interrupted rotation.
- [ ] Review native compilation and signing path and obtain honest build and selected-capability
  evidence. Manual physical phone checks are **skipped by owner; unverified**.
- [ ] Verify recovery documentation and full applicable repository release gates before closure.

## Milestone log

- Read the phase protocol, master roadmap, current architecture, native architecture and
  milestones. Inspected existing client and Core test inventory, historical M2/MVP 1 scope and
  local tools. The Expo CI workflow pins Node 24.20.0. The installed Node 26 is outside the mobile
  workspace's range. Verified the portable CI version against the official release checksum and
  used it from ignored runtime.
- The locked native graph installed successfully. Formatting, lint, TypeScript, 38 Jest tests
  with coverage, 1,109 license records and both static exports passed. Expo Doctor passed 20/21
  checks, reporting seven SDK 57 patch mismatches. The production audit reported 39 affected
  package entries (29 moderate, eight high, two critical), failing the existing gate.
- Fixed Settings so it confirms local removal only when both secure-storage deletes succeed.
  Failed remote session revocation has a distinct result. A secure-storage failure remains
  visible and retryable, with raw errors kept out of the UI. The 40-test native suite passed
  after adding regressions for unsuccessful removal and simultaneous remote failure.
- The 34 focused Core tests passed. They reuse synthetic signed identity, exact-origin, scope,
  expiration, revocation, denial and replay fixtures. No persistent owner configuration was used.

## Decisions, authority and blockers

- The owner confirmed iOS only on 2026-12-19. The previous Windows Android preflight remains
  historical evidence. The Android SDK license request is withdrawn.
- Qualification calls for the reviewed SDK 58 source on an approved macOS host with Xcode. A
  generic iOS Simulator build can produce the app bundle without launching a device. Verify
  SecureStore integration, the `jarvis-mobile` URL scheme, the QR enrollment camera usage
  description, and omission of microphone and Face ID prompts. Synthetic tests cover credential
  restore, signed status, rotation and erase failures. Physical iPhone behavior stays unverified.
  [Expo CLI build-only workflow](https://docs.expo.dev/more/expo-cli/#build-only-workflow).
  [Expo SecureStore](https://docs.expo.dev/versions/v58.0.0/sdk/securestore/).
- No approved iOS build host is available to the current Windows session. A standard GitHub-hosted
  macOS runner is a potential $0 build host for the public repository. The candidate is held
  locally, so a hosted build requires authority for its source transfer. Physical distribution
  requires separate provisioning and signing authority.
  [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions).
  [Expo iOS cloud device builds](https://docs.expo.dev/tutorial/eas/ios-development-build-for-devices/).

## Verification and measurements

- `npm.cmd ci --no-audit` under Node 24.20.0, followed by the individual `mobile/package.json`
  verification scripts so a failed advisory check did not prevent collecting later export evidence.
- Repaired-source Jest coverage: 92.07% statements, 87.25% branches, 93.81% functions, 94.06% lines.
- Core focus: `test_remote_signing_vectors.py`, `test_remote_signing.py`, `test_remote_origin.py`,
  `test_phase8_remote_identity.py`, `test_phase8_remote_web.py` and
  `test_phase8_remote_identity_security.py` (34 passed).
- Full Core: 2,342 passed, three skipped, 87.11% coverage with an 85% floor. Base Python and Garmin
  bridge locks and isolated environments verified. Ruff format/lint, mypy, the base/optional/Garmin
  Python advisory scans and baseline Gitleaks passed. The pre-existing Python environments were
  left in place. Automated PWA checks passed 175 Node tests, 72 desktop accessibility cases and
  nine `prototype-text` cases.
- Expo SDK 57 patch alignment and non-forced npm audit fixes are isolated in
  `runtime/p21/patch-candidate`. The clean install passed Expo Doctor 21/21. Production audit
  retained 25 moderate and three high entries along the Router/query-string/decode-uri-component
  chain. The gate remained failed.
- Expo SDK 58 and React Native 0.88 evaluated in `runtime/p21/sdk58-candidate`. Router 58 removes
  the affected query-string path. After normal compatible transitive updates, the candidate
  production audit was down to 20 moderate, zero high and zero critical. Migrated maintained
  test dependencies to Jest 30 and React Native Testing Library 14 with async component assertions.
  Reviewed MIT-0 for the candidate's indirect CSS test dependency. Unknown license expressions
  still fail the existing scanner.
  [Expo SDK 58](https://expo.dev/changelog/sdk-58).
  [React Native Testing Library 14 migration](https://oss.callstack.com/react-native-testing-library/docs/start/migration-v14).
  [MIT-0 SPDX text](https://spdx.org/licenses/MIT-0.html).
- SDK 58 clean lock install and `npm.cmd run verify` passed. Format, lint and TypeScript passed.
  Jest passed all 40 tests at 92.07% statements, 87% branches, 93.81% functions and 94.06% lines.
  Expo Doctor passed 20/20 checks, license scan covered 1,476 package entries, and Android and iOS
  static exports passed. Candidate lock SHA-256:
  `83392d045d1fedfeacf74fa2aad7674d0e4e7e643b6b6b58906c2bdc83fab15d`.
- Local build preflight confirmed the `jarvis-mobile` scheme and absence of application IDs or a
  local mobile toolchain for the pending target. Bundles are JavaScript/asset exports. Native
  binaries and signing remain unverified. Physical phone checks are **skipped by owner; unverified**.
- Closeout recheck on 2026-12-05 confirmed the published SDK 57 production advisory gate still
  fails with 29 moderate, eight high and two critical package entries. Its manifests match the
  documentation publication at `b70a91b`.
- Ran the mobile verification suite again after narrowing the candidate's native permissions.
  All 40 tests, Expo Doctor 20/20, 1,476 license records and both static exports passed. The
  unchanged SDK 58 lock retained 20 moderate, zero high and zero critical production entries.
- Generated a disposable Android project with `expo prebuild --platform android --no-install`.
  Its main manifest retained the camera and `jarvis-mobile` scheme, referenced the SecureStore
  backup exclusions, and marked microphone, storage and overlay permissions for removal.
  The debug templates still declare the development overlay permission. The Android template
  reported that automatic system appearance needs `expo-system-ui`. No merged manifest or
  binary was produced. iOS `expo config --type introspect` retained the camera rationale and
  custom scheme and omitted microphone and Face ID usage descriptions.
  [Expo native project generation](https://docs.expo.dev/workflow/continuous-native-generation/).
  [Expo permission configuration](https://docs.expo.dev/guides/permissions/).
- Rechecked the held SDK 58 candidate on 2026-12-07. The production audit still passes with
  20 moderate, zero high and zero critical entries. All 34 focused Core identity tests passed.
  Verified portable Temurin JDK 17.0.21.1 and the generated project's Gradle 9.4.1 distribution
  against their published checksums and ran both version commands. The generated SDK pins are
  compile API 37, target API 36, Build Tools 37.0.0 and NDK 27.1.12297006.
- A fresh lock install and Android prebuild at `runtime/p21/native-build/source/mobile` reproduced
  the project from the held patch without lock drift. The generated release uses the disposable
  `invalid.jarvis.phase21rehearsal` ID and an empty signing configuration. Google lists the
  compile platform as `platforms;android-37.0`. This was an Android-only rehearsal.
  [Android SDK setup](https://developer.android.com/about/versions/17/setup-sdk).
- Rechecked the held SDK 58 candidate's production audit on 2026-12-19. It passes with 21 moderate,
  zero high and zero critical entries. Confirmed the reviewed patch digest and the iOS
  `WHEN_UNLOCKED_THIS_DEVICE_ONLY` SecureStore setting.

## Known limits, recovery and deferred scope

The current native app shell is a client of Core. It does not implement native chat or Garmin.
Existing disposable tests and historical procedures cover portions of connection and recovery.
The historical four-milestone native MVP is outside the selected qualification scope. No milestone
has independent native target acceptance. Primary laptop/PWA delivery remains 19/19 receipts.

## Publication and resumption

- The credential-erase repair stays in the working checkout while the committed mobile dependency
  gate fails. The passing SDK 58 candidate, its manifests and generated files stay in ignored
  runtime under the native dependency publication hold. GitHub progress publication covers
  documentation only.
- Local review patch `runtime/p21/wrap-4bbe5873/phase21-sdk58-reviewed.patch` applies to
  `b70a91b6b37360aff9bbd1ca3f1265dd602b3ccd`. A fresh archive reproduced all nine candidate files
  byte-for-byte with `git apply`. The patch SHA-256 is
  `b8f694a8cdd61aa1a35f4cf5dacdcf670c5e0b900417398019fdeed6b395c520`. The secret scan passed.
- If the owner resumes native qualification, use an approved macOS and Xcode path for iOS
  compilation. Record the exact simulator artifact and observed permission and packaging
  results. The prior instruction to start Phase 22 remains conditional on Phase 21 completion.
