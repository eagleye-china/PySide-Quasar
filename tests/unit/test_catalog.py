"""Quasar 全生态对标台账回归：生成物 / 签名 / 法源链 / 门禁可复跑。

法源链：
  ../pyside-nova/upstream/manifest-2.35.5.json  （唯一上游清单 156 条）
  ../pyside-nova/upstream/quasar-pin.json       （pinned / observed 双轨）
  parity/catalog_rules.json                     （唯一手写规则）
  parity/quasar_catalog.json + docs/CATALOG.md  （生成物，禁手改）
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
NOVA = ROOT.parent / "pyside-nova"
MANIFEST = NOVA / "upstream" / "manifest-2.35.5.json"
PIN = NOVA / "upstream" / "quasar-pin.json"
CATALOG = ROOT / "parity" / "quasar_catalog.json"
VIEW = ROOT / "docs" / "CATALOG.md"

EXPECTED_OOS = {
    # 6 个 Web/Vue 专属组件
    "QNoSsr", "QFormChildMixin", "QIntersection", "QResizeObserver",
    "QScrollObserver", "QResponsive",
    # 4 个浏览器专属插件
    "AddressbarColor", "AppWakeLock", "Meta", "SessionStorage",
}
EXPECTED_DISPOSITION = {
    "out_of_scope": 10, "service": 16, "directive": 13,
    "widget": 67, "alias": 20, "family": 30,
}


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _canonical(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _run(script: str, *args: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src"),
           "QT_QPA_PLATFORM": "offscreen"}
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts" / script), *args],
        cwd=ROOT, env=env, capture_output=True, text=True, check=False,
    )


@pytest.fixture(scope="module")
def catalog():
    return _load(CATALOG)


def test_catalog_totals(catalog) -> None:
    t = catalog["totals"]
    assert len(catalog["entries"]) == 156
    assert t["upstream_entries"] == 156
    assert t["in_scope"] == 146
    assert t["out_of_scope"] == 10
    assert t["unmapped"] == 0
    assert t["by_disposition"] == EXPECTED_DISPOSITION
    assert t["by_type"] == {"component": 123, "directive": 13, "plugin": 20}
    assert t["in_scope"] + t["out_of_scope"] == 156
    assert sum(t["by_disposition"].values()) == 156
    assert sum(t["by_layer"].values()) == 156


def test_out_of_scope_exact(catalog) -> None:
    """面外 10 条如实登记、不算覆盖、不造空壳。"""
    oos = {r["quasar"] for r in catalog["entries"]
           if r["disposition"] == "out_of_scope"}
    assert oos == EXPECTED_OOS
    for r in catalog["entries"]:
        if r["disposition"] == "out_of_scope":
            assert r["qt_class"] is None
            assert r["layer"] is None


def test_signature_recomputed(catalog) -> None:
    """签名覆盖逐条 disposition/qt_class/layer，漂移即红。"""
    sig = catalog["signature"]
    assert len(sig) == 64 and all(c in "0123456789abcdef" for c in sig)
    sig_src = _canonical([
        {"q": r["quasar"], "t": r["upstream_type"], "d": r["disposition"],
         "c": r["qt_class"], "l": r["layer"]} for r in catalog["entries"]
    ])
    assert hashlib.sha256(sig_src.encode("utf-8")).hexdigest() == sig
    assert catalog["upstream_signature"] == _load(MANIFEST)["signature"]


def test_version_imprint_triple_source(catalog) -> None:
    """pinned 2.35.5 三源一致；observed 2.36.0 只登记、不投影。"""
    manifest = _load(MANIFEST)
    pin = _load(PIN)
    assert manifest["pinned_version"] == "2.35.5"
    assert pin["pinned_version"] == "2.35.5"
    assert catalog["pinned_version"] == "2.35.5"
    assert pin["observed_version"] == "2.36.0"
    assert "Inspired by" in catalog["relationship"]
    assert "非" in catalog["relationship"]  # 否认 fork / port / derived-from


def test_generator_idempotent() -> None:
    proc = _run("gen_catalog.py", "--check")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "PASS" in proc.stdout


def test_catalog_gate_green() -> None:
    proc = _run("check_catalog.py")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "RESULT: PASS (11/11)" in proc.stdout


def test_view_is_generated(catalog) -> None:
    text = VIEW.read_text(encoding="utf-8")
    assert text.startswith("# pyside-quasar · Quasar 全生态对标台账")
    assert f"`{catalog['signature'][:16]}…`" in text
    assert "禁手改" in text
