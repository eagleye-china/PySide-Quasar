# src/pyside_quasar/core/utils/animation.py
"""动画工具：基于 QVariantAnimation 的属性插值（Qt 原生，无 QSS）。"""
from __future__ import annotations

from PySide6.QtCore import QVariantAnimation


def make_animation(start: float, end: float, duration_ms: int = 240,
                    on_value=None) -> QVariantAnimation:
    """构造一个 0→1 的数值动画；on_value 回调接收当前浮点值。"""
    anim = QVariantAnimation()
    anim.setStartValue(float(start))
    anim.setEndValue(float(end))
    anim.setDuration(duration_ms)
    if on_value is not None:
        anim.valueChanged.connect(on_value)
    return anim


__all__ = ["make_animation"]
