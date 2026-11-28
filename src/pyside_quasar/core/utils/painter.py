# src/pyside_quasar/core/utils/painter.py
"""绘制工具：圆角矩形路径构造（Zero QSS，纯 QPainter 辅助）。"""
from __future__ import annotations

from PySide6.QtCore import QRectF
from PySide6.QtGui import QPainterPath


def rounded_path(rect: QRectF, radius: float) -> QPainterPath:
    """构造圆角矩形路径；radius 为 0 时退化为直角矩形。"""
    path = QPainterPath()
    path.addRoundedRect(rect, radius, radius)
    return path


def pill_path(rect: QRectF) -> QPainterPath:
    """胶囊路径（半径 = 短边一半）。"""
    return rounded_path(rect, min(rect.width(), rect.height()) / 2.0)


__all__ = ["pill_path", "rounded_path"]
