# src/pyside_quasar/layouts/main_layout.py
"""MainLayout — 对标 Quasar QLayout 主布局壳（Header / Page / Footer 三段）。"""
from __future__ import annotations

from ..components.containers.navigation import Footer, Header, Page
from .base_layout import QuasarLayout


class MainLayout(QuasarLayout):
    """真实三段式主布局：构造时装配 Header + Page + Footer。"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.header = Header()
        self.page = Page()
        self.footer = Footer()
        self.add_widget(self.header)
        self.add_widget(self.page)
        self.add_stretch(1)
        self.add_widget(self.footer)


__all__ = ["MainLayout"]
