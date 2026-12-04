from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from jarvis.cli import app
from jarvis.config import Settings
from jarvis.gestures.fakes import FakeHandLandmarkDetector
from jarvis.vision.bootstrap import VisionCaptureComponents
from jarvis.vision.fakes import FakeCaptureIndicator, FakeFrameSource
from jarvis.vision.session import CaptureController
from jarvis.vision.settings_store import VisionSettingsFile
from tests.unit.gesture_fixtures import hand

runner = CliRunner()


def test_vision_enable_status_disable_never_start_capture(tmp_path) -> None:  # type: ignore[no-untyped-def]
    environment = {
        "JARVIS_DATA_DIR": str(tmp_path),
        "JARVIS_VISION_CAPTURE_ENABLED": "false",
    }

    enabled = runner.invoke(app, ["vision", "enable"], env=environment)
    status = runner.invoke(app, ["vision", "status"], env=environment)
    disabled = runner.invoke(app, ["vision", "disable"], env=environment)

    assert enabled.exit_code == 0
    assert "host gate remains disabled" in enabled.stdout
    assert status.exit_code == 0
    assert "inactive" in status.stdout
    assert disabled.exit_code == 0
    assert "kill switch enabled" in disabled.stdout


def test_vision_capture_fails_before_source_open_when_host_gate_off(tmp_path) -> None:  # type: ignore[no-untyped-def]
    environment = {
        "JARVIS_DATA_DIR": str(tmp_path),
        "JARVIS_VISION_CAPTURE_ENABLED": "false",
    }
    assert runner.invoke(app, ["vision", "enable"], env=environment).exit_code == 0

    result = runner.invoke(
        app,
        [
            "vision",
            "capture",
            "--source",
            "camera",
            "--width",
            "2",
            "--height",
            "2",
        ],
        env=environment,
    )

    assert result.exit_code == 1
    assert "host vision capture configuration is disabled" in result.stdout


def test_vision_capture_rejects_unbounded_or_unknown_envelope(tmp_path) -> None:  # type: ignore[no-untyped-def]
    environment = {"JARVIS_DATA_DIR": str(tmp_path)}

    unknown = runner.invoke(
        app,
        ["vision", "capture", "--source", "unknown"],
        env=environment,
    )
    oversized = runner.invoke(
        app,
        ["vision", "capture", "--source", "screen", "--width", "1921"],
        env=environment,
    )

    assert unknown.exit_code == 2
    assert oversized.exit_code == 2
    assert "Invalid capture envelope" in unknown.stdout
    assert "Invalid capture envelope" in oversized.stdout


def test_vision_setup_installs_models_only_on_explicit_command(tmp_path, monkeypatch) -> None:  # type: ignore[no-untyped-def]
    installed: list[object] = []

    def install(path):  # type: ignore[no-untyped-def]
        installed.append(path)
        return path / "palm.onnx", path / "hand.onnx"

    monkeypatch.setattr("jarvis.gestures.model_store.install_vision_models", install)
    result = runner.invoke(
        app,
        ["vision", "setup"],
        env={"JARVIS_DATA_DIR": str(tmp_path)},
    )

    assert result.exit_code == 0
    assert installed == [tmp_path / "models" / "vision"]
    assert "verified=2" in result.stdout


def test_vision_gestures_rejects_unbounded_envelope_before_model_or_camera(tmp_path) -> None:  # type: ignore[no-untyped-def]
    result = runner.invoke(
        app,
        ["vision", "gestures", "--duration-ms", "30001"],
        env={"JARVIS_DATA_DIR": str(tmp_path)},
    )

    assert result.exit_code == 2
    assert "Invalid gesture envelope" in result.stdout


@pytest.mark.parametrize(
    ("stop_on_fist", "pose", "expected_frames", "expected_stop"),
    [
        (True, "fist", 3, "consumer_stop"),
        (False, "fist", 5, "frame_limit"),
        (True, "open", 5, "frame_limit"),
    ],
)
def test_gesture_cli_stops_only_selected_capture_on_fist(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    stop_on_fist: bool,
    pose: str,
    expected_frames: int,
    expected_stop: str,
) -> None:
    environment = {"JARVIS_DATA_DIR": str(tmp_path), "JARVIS_VISION_CAPTURE_ENABLED": "true"}
    detectors = []
    sources = []

    def detector_factory(_path: Path) -> FakeHandLandmarkDetector:
        detector = FakeHandLandmarkDetector([(hand(pose),)] * 3)
        detectors.append(detector)
        return detector

    def build(settings: Settings) -> VisionCaptureComponents:
        events: list[str] = []
        source = FakeFrameSource(events=events)
        sources.append(source)
        store = VisionSettingsFile(settings.vision_settings_path)
        controller = CaptureController(
            source=source,
            indicator=FakeCaptureIndicator(events=events),
            settings_store=store,
            host_enabled=settings.vision_capture_enabled,
        )
        return VisionCaptureComponents(store, source, controller)  # type: ignore[arg-type]

    monkeypatch.setattr(
        "jarvis.gestures.opencv_detector.OpenCVDNNHandLandmarkDetector", detector_factory
    )
    monkeypatch.setattr("jarvis.vision.bootstrap.build_vision_capture", build)
    assert runner.invoke(app, ["vision", "enable"], env=environment).exit_code == 0
    args = ["vision", "gestures", "--width", "2", "--height", "2", "--frames", "5"]
    if stop_on_fist:
        args.append("--stop-on-fist")

    for _ in range(2):
        result = runner.invoke(app, args, env=environment)
        assert result.exit_code == 0, result.output
        assert f"frames={expected_frames} events=1" in result.stdout
        assert f"stop={expected_stop}" in result.stdout
        assert ("Gesture:" in result.stdout) is not stop_on_fist
        assert "no action proposed or executed" in " ".join(result.stdout.split())
        source = sources[-1]
        assert source.capture_count == expected_frames
        assert source.events[:2] == ["indicator:show", "source:open"]
        assert source.events[2 + expected_frames : 4 + expected_frames] == [
            "source:close",
            "indicator:clear",
        ]
        assert source.last_frame is not None and source.last_frame.released
        assert detectors[-1].closed

    assert runner.invoke(app, ["vision", "disable"], env=environment).exit_code == 0
    result = runner.invoke(app, args, env=environment)
    assert result.exit_code == 1
    assert sources[-1].open_count == 0
