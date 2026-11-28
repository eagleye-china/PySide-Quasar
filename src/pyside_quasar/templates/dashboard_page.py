# src/pyside_quasar/templates/dashboard_page.py
"""DashboardPage — 仪表盘业务模板页（真实装配 Card / Tabs / Progress）。"""
from __future__ import annotations

from ..components.containers.card import Card, CardSection
from ..components.primitives.progress import LineProgress
from .base_page import QuasarPage


class DashboardPage(QuasarPage):
    """仪表盘页：概览卡片 + 进度区。"""

    def __init__(self, parent=None):
        super().__init__(parent, title="Dashboard")
        self.summary = Card()
        self.summary_section = CardSection()
        self.progress = LineProgress()
        self.add_widget(self.summary)
        self.add_widget(self.summary_section)
        self.add_widget(self.progress)


__all__ = ["DashboardPage"]
