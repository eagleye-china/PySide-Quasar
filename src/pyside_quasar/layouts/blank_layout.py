# src/pyside_quasar/layouts/blank_layout.py
"""BlankLayout — 空白布局壳（无预置分区，供自绘页面直接装配）。"""
from __future__ import annotations

from .base_layout import QuasarLayout


class BlankLayout(QuasarLayout):
    """真实空白布局：仅持有 root QVBoxLayout，零预置 widget。"""


__all__ = ["BlankLayout"]
