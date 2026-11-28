# src/pyside_quasar/layouts/base_layout.py
"""Layouts 公共基类：真实 QWidget 容器 + QVBoxLayout 组合（Zero QSS）。"""
from __future__ import annotations

from PySide6.QtWidgets import QVBoxLayout, QWidget


class QuasarLayout(QWidget):
    """所有布局壳的基类：持有一个 QVBoxLayout，可 add_widget / add_layout。"""

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self._root = QVBoxLayout(self)
        self._root.setContentsMargins(0, 0, 0, 0)
        self._root.setSpacing(0)

    @property
    def root(self) -> QVBoxLayout:
        return self._root

    def add_widget(self, widget: QWidget) -> None:
        self._root.addWidget(widget)

    def add_stretch(self, stretch: int = 1) -> None:
        self._root.addStretch(stretch)


__all__ = ["QuasarLayout"]
