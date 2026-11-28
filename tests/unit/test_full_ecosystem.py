"""Quasar 全生态覆盖回归：台账逐条类可实例化 / 可绘制 / 指令可挂载 / 服务可用。

以 parity/quasar_catalog.json 为驱动，不手写 156 条清单；适用域内 146 条
（去重 112 个 qt_class）逐个走真实 Qt 能力；面外 10 条不参与实例化。
"""
from __future__ import annotations

import inspect
import json
from pathlib import Path

import pytest
from PySide6.QtCore import QObject
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QApplication, QStackedWidget, QWidget

import pyside_quasar as pq

ROOT = Path(__file__).resolve().parents[2]
CATALOG = json.loads((ROOT / "parity" / "quasar_catalog.json").read_text(encoding="utf-8"))

QT_CLASSES = sorted({
    r["qt_class"] for r in CATALOG["entries"]
    if r["disposition"] != "out_of_scope" and r["qt_class"]
})

# 带参契约：构造必须有真实依赖，按既有签名提供，不算缺陷、不绕过。
PARAM_CONTRACT = {
    "Badge": lambda: pq.Badge(QWidget(), content=3),
    "TabItem": lambda: pq.TabItem("home"),
}
# 台账之外的额外公开面带参契约（L0 基建 / Card 族），一并验证。
EXTRA_CONTRACT = {
    "Router": lambda: pq.Router(QStackedWidget()),
    "CardMedia": lambda: pq.CardMedia(QPixmap(10, 10)),
}

LAYOUTS_TEMPLATES = (
    "MainLayout", "AuthLayout", "BlankLayout", "QuasarLayout", "AuthCard",
    "LoginPage", "DashboardPage", "SettingsPage", "QuasarPage",
)


def _grab_ok(widget: QWidget) -> bool:
    widget.resize(120, 60)
    return not widget.grab().isNull()


@pytest.mark.parametrize("name", QT_CLASSES)
def test_catalog_class_usable(qapp: QApplication, name: str) -> None:
    """台账适用域每条 qt_class：可实例化、自绘类可离屏 grab、指令可挂载。"""
    obj = getattr(pq, name)
    if name in PARAM_CONTRACT:
        inst = PARAM_CONTRACT[name]()
    elif inspect.isclass(obj) and issubclass(obj, (QWidget, QObject)):
        inst = obj()
    else:
        inst = obj  # theme_manager 单例
    assert inst is not None, f"{name} 构造失败"
    if isinstance(inst, QWidget):
        assert _grab_ok(inst), f"{name} 离屏 grab 失败"
    if isinstance(inst, QObject) and name.endswith("Directive"):
        target = QWidget()
        inst.attach(target)
        inst.detach()


def test_directives_are_13_and_attachable(qapp: QApplication) -> None:
    directives = sorted({r["qt_class"] for r in CATALOG["entries"]
                         if r["disposition"] == "directive"})
    assert len(directives) == 13
    for name in directives:
        d = getattr(pq, name)()
        assert isinstance(d, QObject)
        assert callable(getattr(d, "attach", None))
        assert callable(getattr(d, "detach", None))
        assert callable(getattr(d, "eventFilter", None))
        target = QWidget()
        d.attach(target)
        d.detach()


def test_services_are_16_and_instantiable(qapp: QApplication) -> None:
    services = sorted({r["qt_class"] for r in CATALOG["entries"]
                       if r["disposition"] == "service"})
    assert len(services) == 16
    for name in services:
        obj = getattr(pq, name)
        if inspect.isclass(obj) and issubclass(obj, QObject):
            assert obj() is not None
        else:
            assert isinstance(obj, QObject)  # theme_manager 单例


def test_spinner_family_is_parametrized() -> None:
    """QSpinner 23 变体归纳为 SpinnerType 枚举，而非 23 个空壳。"""
    assert len(pq.SpinnerType) == 23
    spinner = pq.Spinner()
    assert spinner is not None


def test_extra_contracts(qapp: QApplication) -> None:
    """台账之外公开面的带参契约同样真实可用。"""
    for name, factory in EXTRA_CONTRACT.items():
        inst = factory()
        assert inst is not None, f"{name} 带参构造失败"
        if isinstance(inst, QWidget):
            assert _grab_ok(inst)


def test_layouts_and_templates(qapp: QApplication) -> None:
    for name in LAYOUTS_TEMPLATES:
        widget = getattr(pq, name)()
        assert isinstance(widget, QWidget), f"{name} 非 QWidget"
        assert _grab_ok(widget), f"{name} 离屏 grab 失败"


def test_theme_toggle_redraw_all_widgets(qapp: QApplication) -> None:
    """明暗切换后，全部可无参构造的自绘组件仍能重绘。"""
    from pyside_quasar.core.theme import ThemeMode, theme_manager

    before = theme_manager.mode
    widgets = [
        getattr(pq, name) for name in QT_CLASSES
        if name not in PARAM_CONTRACT
        and inspect.isclass(getattr(pq, name))
        and issubclass(getattr(pq, name), QWidget)
    ]
    assert len(widgets) >= 80
    try:
        theme_manager.set_mode(ThemeMode.LIGHT)
        for cls in widgets:
            w = cls()
            assert _grab_ok(w), f"{cls.__name__} 亮色主题重绘失败"
        theme_manager.set_mode(ThemeMode.DARK)
        for cls in widgets:
            w = cls()
            assert _grab_ok(w), f"{cls.__name__} 暗色主题重绘失败"
    finally:
        theme_manager.set_mode(before)
