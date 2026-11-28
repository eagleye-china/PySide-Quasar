"""真实组件离屏实例化冒烟测试（覆盖全部可无参构造组件）。"""
from __future__ import annotations

import pytest
from PySide6.QtWidgets import QApplication, QWidget

import pyside_quasar as pq

# Badge 需 target_widget，单独测试；其余组件可无参构造。
NO_ARG_COMPONENTS = (
    "Avatar", "AvatarGroup", "Button", "Card", "CardActions",
    "CardSection", "ChatMessage", "Checkbox", "CircleProgress",
    "Dialog", "Input", "LineProgress", "Radio", "Switch", "Tabs",
    "Toast", "Tooltip",
)


@pytest.mark.parametrize("name", NO_ARG_COMPONENTS)
def test_component_instantiates(qapp: QApplication, name: str) -> None:
    """每个真实组件可无参构造且为 QWidget。"""
    widget = getattr(pq, name)()
    assert isinstance(widget, QWidget), f"{name} 非 QWidget"
    assert widget.objectName() or name.lower() in type(widget).__name__.lower()


def test_badge_attaches_to_target(qapp: QApplication) -> None:
    """Badge 采用组合模式：attach 到目标 widget，不独立构造。"""
    target = QWidget()
    badge = pq.Badge(target, content=3)
    assert badge is not None
    assert hasattr(badge, "setText") or hasattr(badge, "set_content")


def test_theme_toggle_roundtrip(qapp: QApplication) -> None:
    """主题切换后所有语义 token 仍可解析，且能切回暗色。"""
    from pyside_quasar.core.theme import ThemeMode, theme_manager

    before = theme_manager.mode
    theme_manager.toggle()
    assert theme_manager.mode in (ThemeMode.LIGHT, ThemeMode.DARK)
    for token in ("background", "surface", "border", "text_primary",
                  "text_secondary", "hover", "primary", "negative",
                  "positive", "warning", "text_on_primary", "on_surface"):
        value = theme_manager.get_color(token)
        assert isinstance(value, str) and value, f"token {token} 缺失"
    theme_manager.set_mode(before)
