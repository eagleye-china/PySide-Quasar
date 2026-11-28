"""pyside-quasar · 公开 API 面回归测试（全生态现行口径）。

铁律：__all__ 中每个名称必须可解析；台账适用域每条 qt_class 必须在 API 面。
1.0.0 封版期的「空壳名黑名单」已撤销，见 test_catalog_classes_in_api。
"""
from __future__ import annotations

import pyside_quasar as pq


def test_version_sealed() -> None:
    """版本元数据为 1.0.0（pyproject 与运行时双源一致；升版归 CSA）。"""
    assert pq.__version__ == "1.0.0", pq.__version__
    assert pq.__version_info__ == (1, 0, 0)


def test_all_names_resolvable() -> None:
    """__all__ 中非元信息名称 100% 可解析，零 False。"""
    avail = pq.get_available_components()
    assert avail, "API 面不可为空"
    assert all(avail.values()), f"存在不可解析名称: {[k for k, v in avail.items() if not v]}"


def test_catalog_classes_in_api() -> None:
    """全生态口径：台账适用域每条 qt_class 必须在公开 API 面且可解析。

    1.0.0「真实资产封版」期的「空壳名黑名单」已随 CSA 新指令撤销 ——
    Table / Slider / Chip / Drawer / Notification / layouts / templates 等
    现在都是真实实现，改用基于 quasar_catalog.json 的正向覆盖断言。
    """
    import json
    from pathlib import Path

    root = Path(__file__).resolve().parents[2]
    catalog = json.loads((root / "parity" / "quasar_catalog.json").read_text(encoding="utf-8"))
    covered = 0
    for record in catalog["entries"]:
        if record["disposition"] == "out_of_scope":
            assert record["qt_class"] is None, f"{record['quasar']} 面外却挂了类"
            continue
        cls = record["qt_class"]
        assert cls, f"{record['quasar']} 适用域却无 qt_class"
        assert cls in pq.__all__, f"{record['quasar']} 的 {cls} 不在 __all__"
        assert hasattr(pq, cls), f"{record['quasar']} 的 {cls} 顶层不可解析"
        covered += 1
    assert covered == catalog["totals"]["in_scope"] == 146


def test_component_classes_are_classes() -> None:
    """核心组件名必须是可实例化的类，而非占位对象。"""
    from PySide6.QtWidgets import QWidget

    for name in ("Button", "Input", "Checkbox", "Switch", "Radio", "Avatar",
                 "Badge", "Card", "Tabs", "Dialog", "Toast", "Tooltip"):
        cls = getattr(pq, name)
        assert isinstance(cls, type), f"{name} 不是类"
        assert issubclass(cls, QWidget), f"{name} 不是 QWidget 子类"
