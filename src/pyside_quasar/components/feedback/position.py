# src/pyside_quasar/components/feedback/position.py
"""Quasar 反馈定位枚举（QNotify / BottomSheet / Toast 共用）。"""
from __future__ import annotations

from enum import Enum


class NotifyPosition(Enum):
    """通知 / 浮层在屏幕上的锚点（对标 Quasar position 属性）。"""

    TOP_LEFT = "top-left"
    TOP = "top"
    TOP_RIGHT = "top-right"
    LEFT = "left"
    CENTER = "center"
    RIGHT = "right"
    BOTTOM_LEFT = "bottom-left"
    BOTTOM = "bottom"
    BOTTOM_RIGHT = "bottom-right"


__all__ = ["NotifyPosition"]
