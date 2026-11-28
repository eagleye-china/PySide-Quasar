# src/pyside_quasar/templates/base_page.py
"""Templates 公共基类：真实 QWidget 页面容器 + QVBoxLayout。"""
from __future__ import annotations

from PySide6.QtWidgets import QVBoxLayout, QWidget


class QuasarPage(QWidget):
    """业务页面基类：持有 root QVBoxLayout，可装配任意组件。"""

    def __init__(self, parent: QWidget | None = None, title: str = ""):
        super().__init__(parent)
        self._title = title
        self._root = QVBoxLayout(self)
        self._root.setContentsMargins(16, 16, 16, 16)
        self._root.setSpacing(12)

    @property
    def title(self) -> str:
        return self._title

    @property
    def root(self) -> QVBoxLayout:
        return self._root

    def add_widget(self, widget: QWidget) -> None:
        self._root.addWidget(widget)


__all__ = ["QuasarPage"]
