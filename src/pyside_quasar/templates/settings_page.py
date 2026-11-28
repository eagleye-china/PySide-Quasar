# src/pyside_quasar/templates/settings_page.py
"""SettingsPage — 设置业务模板页（真实装配 Tabs / Switch / Select）。"""
from __future__ import annotations

from ..components.containers.tabs import Tabs
from ..components.data.collections import Select
from ..components.primitives.input import Switch
from .base_page import QuasarPage


class SettingsPage(QuasarPage):
    """设置页：分类标签 + 开关 + 下拉选择。"""

    def __init__(self, parent=None):
        super().__init__(parent, title="Settings")
        self.tabs = Tabs()
        self.dark_mode = Switch()
        self.language = Select()
        self.add_widget(self.tabs)
        self.add_widget(self.dark_mode)
        self.add_widget(self.language)


__all__ = ["SettingsPage"]
