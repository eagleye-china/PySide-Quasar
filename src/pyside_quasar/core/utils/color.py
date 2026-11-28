# src/pyside_quasar/core/utils/color.py
"""颜色工具：基于 theme token 派生 QColor（不引入硬编码色）。"""
from __future__ import annotations

from PySide6.QtGui import QColor

from ..theme import theme_manager


def with_alpha(token: str, alpha: int) -> QColor:
    """取语义 token 色并设 alpha（0~255）。"""
    color = QColor(theme_manager.get_color(token))
    if not color.isValid():
        color = QColor(theme_manager.get_color("text_primary"))
    color.setAlpha(max(0, min(255, int(alpha))))
    return color


__all__ = ["with_alpha"]
