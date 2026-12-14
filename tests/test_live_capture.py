"""Live capture acceptance for the Tracy adapter.

Gated by ``DCC_MCP_TRACY_LIVE_TEST=1``. The dedicated CI job compiles a small
instrumented target, points the adapter at the official Tracy capture/export
utilities, and exercises the real capture -> export -> summarize path. Source
tests alone never prove that the host utilities and an instrumented target work
end to end, so this test is the machine-readable evidence behind the
``partial`` capability grade.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import time
from pathlib import Path

import pytest

from dcc_mcp_tracy import runtime

pytestmark = pytest.mark.skipif(
    os.environ.get("DCC_MCP_TRACY_LIVE_TEST") != "1",
    reason="live Tracy capture requires the dedicated CI job",
)


def _require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        pytest.skip(f"{name} is not configured")
    return value


def test_live_capture_export_summarize(tmp_path: Path) -> None:
    target = _require_env("DCC_MCP_TRACY_TEST_TARGET")
    capture = _require_env("DCC_MCP_TRACY_CAPTURE")
    csvexport = _require_env("DCC_MCP_TRACY_CSVEXPORT")

    assert Path(target).is_file(), "instrumented target was not built"
    assert shutil.which(capture) or Path(capture).is_file(), "capture utility missing"
    assert shutil.which(csvexport) or Path(csvexport).is_file(), "CSV exporter missing"

    process = subprocess.Popen([target, "20"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        # Give the instrumented target time to start its profiler server on 8086.
        time.sleep(1)
        assert process.poll() is None, "instrumented target exited before capture"

        trace = tmp_path / "live.tracy"
        captured = runtime.capture_trace(
            str(trace), seconds=4, capture_command=capture
        )
        assert captured["size_bytes"] > 0, "capture produced an empty trace"

        csv = tmp_path / "zones.csv"
        exported = runtime.export_csv(str(trace), str(csv), csv_command=csvexport)
        assert exported["size_bytes"] > 0, "CSV export produced no data"

        summary = runtime.summarize_csv(str(csv))
        assert summary["zone_count"] > 0, "no Tracy zones were captured from the live target"
    finally:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)
