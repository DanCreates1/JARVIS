# Phase 20 — Vision and gestures

- Status: `blocked-external`
- Started / updated: 2026-12-03 / 2026-12-03
- Namespace: current numbered roadmap
- Recommended Codex model / reasoning: `gpt-6-astra` / `xhigh`, `ultra` for authority decisions
- Last verified milestone / next action: camera-free implementation and local release gates passed / authorized target webcam evidence remains open

## Objective and scope

Select a hands-free privacy stop for one deliberately started laptop gesture session. A closed fist
ends only that capture. Reuse the trusted-local CLI, dual capture gates, visible indicator, isolated
Windows source, pinned local models and temporal recognizer. Phase 13 remains the sole path for
typed Windows actions. This feature needs no action proposal, policy change, PWA endpoint or cloud
processing. Continuous capture, biometric identity, screen analysis and production activation are
outside this selection.

## Baseline and preservation

- Clean `main` at `83ea11c18d6bf918e2226823281a4554ba3ffc03` matched tracking and live GitHub
  when work started. Phase 13 and Phase 19 are complete.
- Legacy Phase 7 ships capture, local palm/landmark inference and an isolated typed proposal bridge.
  Its target webcam stream was effectively black. Its public HaGRID matrix supplies historical
  evidence for recorded hands. Current acceptance needs fresh evidence.
- Preserve `prototype-text`, base and optional dependency locks, and the native publication hold.

## Acceptance checklist

Targets frozen before measurement:

- [x] The explicit stop option ends the current session on one confirmed fist. Default recognition,
  open palm, pinch, roll, uncertainty and other sessions never select the fist stop. No additional
  frame request follows a recognized stop. Release the last frame and close the source before
  clearing the indicator. Verify gate denial, source loss, cancellation, replay and restart.
- [x] Re-run the fixed synthetic capture, gesture and action-boundary checks. Require at least
  1,000 gesture sequences with macro precision and recall ≥0.95 and each gesture ≥0.90, at least
  36,000 negative frames with ≤0.1 false activations/hour, and classifier p95 ≤5 ms over at least
  10,000 frames with ≤50 MiB RSS growth. Require zero unauthorized effects or escalations.
- [x] Re-run the hash-pinned public matrix on the Windows laptop using both pinned ONNX files.
  Require all three static gesture classes, all eight recorded fist conditions, zero wrong labels,
  zero similar-gesture or no-hand false events, and detector p95 ≤100 ms within that matrix.
  Exercise the stop option through the normal CLI with synthetic frames, independent of the matrix.
- [ ] Current authorized laptop webcam evidence would require two deliberately performed fist
  stops within the existing session limits and one negative session without a false stop. The
  proposed envelope was camera:0 at 640×480/10 FPS, up to three visible sessions at ≤30 seconds,
  local aggregate-only output, zero saved media and zero Windows actions. Owner selected
  camera-free verification on 2026-12-03. Webcam capture remains unverified. Physical phone
  checks **skipped by owner; unverified**.
- [x] Verify model hashes/licenses, disabled settings and recovery with disposable state. Run the
  applicable local locks, quality, audit, PWA regression, documentation and secret gates.

## Milestone log

- Reviewed current protocol, full roadmap, architecture, Phase 13 boundary and Legacy Phase 7
  evidence. The phase request selects this deferred option. Scoped the new product route to a
  local stop signal internal to the current capture controller.
- Implemented `vision gestures --stop-on-fist`. The recognizer's confirmed fist synchronously
  signals its controller. The controller releases the triggering frame and records a consumer
  stop before another frame request. The CLI prints aggregate counts and the stop reason in this
  mode. Vision creates no approval, action or broker request.
- Foreground cancellation now drains pending async source work before clearing the indicator.
  Pre-cancelled sessions leave the source unopened. A completed frame abandoned during cancellation
  is zeroed. The isolated camera/screen worker and persistent kill settings retain their contracts.
- Focused Windows suites passed 59 tests. The initial test run exposed a Rich terminal line-wrap
  in the receipt assertion. Matching whitespace-normalized output resolved it.

## Decisions, authority and blockers

The owner selected camera-free verification. Synthetic and public fixture work proceeds on the
target Windows laptop. The selected physical webcam acceptance gate cannot be run within this
authority. Existing privacy, application control and security settings apply throughout.

## Verification and measurements

Windows with Python 3.11.9, RTK 1.2.1, uv 0.12.5, Gitleaks 8.30.1 and locked OpenCV 5.0.0.93.
RTK ran the local gates. Fresh `vision setup` fetched and checksum-verified both existing pins.
The isolated `vision doctor` passed all eight checks with host and persistent software gates
disabled. Base package versions match all 69 starting packages. Source and optional locks are
unchanged. Base, Garmin and combined voice/vision strict audits found zero known vulnerabilities.

| Camera-free check | Result |
| --- | --- |
| Legacy capture boundary benchmark | 200 sessions, p50/p95 0.197/0.246 ms, no leaked frame buffers, 100 security scenarios with zero violations |
| Legacy synthetic gesture benchmark | 1,000 sequences, macro and per-gesture precision/recall 1.00, 36,000 negative frames and no false activation. 10,000 classifier frames, p50/p95 0.0114/0.0183 ms, 0.262 MiB RSS growth. |
| Legacy synthetic intent benchmark | 10,000 evaluations with p50/p95 0.146/0.279 ms and 1.590 MiB RSS growth. Zero wrong mappings, authority escalations or direct effects. 36,000 negative/replay/storm events, one rate-bounded proposal, zero proposals after cancel. |
| HaGRID checksum-pinned still-image matrix | 49/56 correct, all eight fist conditions and all three static labels, zero wrong labels and similar-movement false events. Five blank frames had no hand detections. Detector p95 18.731 ms. Seven transformed pinch cases remained unrecognized. |
| Actual CLI and DNN, public-image replay source | Eight fist cases stopped on frame 3. All seven non-fist/blank cases ran to the six-frame cap. Each replay used the existing indicator and controller, verified zeroed frame bytes before source close, and cleared the indicator after close. Output contained only aggregate counts. |
| PWA automated regressions | 175 Node cases and 103 desktop accessibility cases passed across standard, `prototype-text`, `daily-text` and `private-garmin` (72 / 9 / 9 / 13). |

Working Windows pytest passed 2,342 tests, with three existing skips and one warning, at 87.11%
statement/branch coverage in 234.49 seconds. Ruff format and lint, mypy over 194 source files,
both locked environments, strict audits and Git whitespace/history secret checks passed. The
isolated source matched all 461 tracked source, lock, script and test files byte-for-byte and
passed locked setup, Ruff, mypy and the 59 focused tests independently.

The replay and matrix use repeated still images for static poses. The synthetic temporal corpus
supplies the motion evidence. Aggregate receipts are under ignored `runtime/p20/`.
License review covered [palm model Apache-2.0](https://raw.githubusercontent.com/opencv/opencv_zoo/47534e27c9851bb1128ccc0102f1145e27f23f98/models/palm_detection_mediapipe/LICENSE),
[hand-pose model Apache-2.0](https://raw.githubusercontent.com/opencv/opencv_zoo/47534e27c9851bb1128ccc0102f1145e27f23f98/models/handpose_estimation_mediapipe/LICENSE),
the [OpenCV wheel and packaging disclosures](https://pypi.org/project/opencv-python-headless/5.0.0.93/),
[Pillow](https://pillow.readthedocs.io/en/stable/about.html#license), [HaGRID](https://github.com/hukenovs/hagrid)
and [Microsoft camera controls and indicators](https://support.microsoft.com/en-us/windows/privacy/windows-camera-microphone-and-privacy).

## Known limits, recovery and deferred scope

Use the existing persistent kill control, process-level host gate and physical shutter. Fresh
public examples test detector behavior on recorded input. User-specific target webcam accuracy
requires a separate authorized demonstration.

## Publication and resumption

- The source checkpoint covers only the reviewed Phase 20 implementation, regression tests and
  documentation. Exact source refs and fresh CI are checked after push and recorded in ignored
  `runtime/p20/publication.json`. Model files, fixture media and raw evidence stay local.
- Phase 20 remains open until the target webcam evidence is authorized and passes. The primary
  laptop/PWA milestone count remains 19/19 complete. The mobile MVP is outside this work order.
