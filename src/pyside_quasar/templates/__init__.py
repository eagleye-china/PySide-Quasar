# src/pyside_quasar/templates/__init__.py
"""业务模板页导出：LoginPage / DashboardPage / SettingsPage（真实装配）。"""
from .base_page import QuasarPage
from .dashboard_page import DashboardPage
from .login_page import LoginPage
from .settings_page import SettingsPage

__all__ = ["DashboardPage", "LoginPage", "QuasarPage", "SettingsPage"]
