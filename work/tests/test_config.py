import json
import os
import pathlib
import subprocess
import sys
import pytest
import config

def test_config_loads_job_parameters():
    assert config.CHANNEL == "armigon" or len(config.CHANNEL) > 0
    assert config.JOB is not None
    assert config.INPUT_DIR.exists()
    assert config.WORK_DIR.exists()
    assert config.CLIP_MIN_S > 0
    assert config.CLIP_MAX_S >= config.CLIP_MIN_S
    assert isinstance(config.CATEGORIES, list)
    assert len(config.CATEGORIES) > 0
    assert config.LANGUAGE in ("th", "en")
    assert isinstance(config.GAME_OVERRIDES, dict)

def test_config_tool_resolution(monkeypatch):
    monkeypatch.setenv("HIGHLIGHT_FFMPEG", "custom_ffmpeg")
    assert config._tool("HIGHLIGHT_FFMPEG", "ffmpeg") == "custom_ffmpeg"
    monkeypatch.delenv("HIGHLIGHT_FFMPEG", raising=False)

def test_config_fails_without_env_var():
    code_dir = pathlib.Path(__file__).resolve().parents[1]
    env = {k: v for k, v in os.environ.items() if k != "HIGHLIGHT_JOB"}
    r = subprocess.run(
        [sys.executable, "-c", "import config"],
        cwd=code_dir,
        env=env,
        capture_output=True,
        text=True
    )
    assert r.returncode != 0
    assert "HIGHLIGHT_JOB is not set" in r.stderr
