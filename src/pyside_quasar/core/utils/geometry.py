# src/pyside_quasar/core/utils/geometry.py
"""几何工具：内缩矩形、居中矩形（纯 QtCore 计算）。"""
from __future__ import annotations

from PySide6.QtCore import QRectF


def inset(rect: QRectF, dx: float, dy: float | None = None) -> QRectF:
    """四边等量内缩；dy 省略时与 dx 相同。"""
    dy = dx if dy is None else dy
    return rect.adjusted(dx, dy, -dx, -dy)


def centered(outer: QRectF, width: float, height: float) -> QRectF:
    """在 outer 中构造居中的 width×height 矩形。"""
    return QRectF(
        outer.center().x() - width / 2.0,
        outer.center().y() - height / 2.0,
        width,
        height,
    )


__all__ = ["centered", "inset"]
