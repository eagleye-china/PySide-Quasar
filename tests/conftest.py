"""pytest 全局夹具：无头 Qt 应用 + 主题状态复位。

不依赖 pytest-qt（CI 与本地环境均未安装），用 PySide6 原生 QApplication
配合 ``QT_QPA_PLATFORM=offscreen`` 实现纯无头测试。
"""

from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from pyside_quasar.core.theme import ThemeMode, theme_manager  # noqa: E402


@pytest.fixture(scope="session")
def qapp() -> QApplication:
    """会话级 QApplication；已有实例时复用。"""
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    return app


@pytest.fixture(autouse=True)
def _reset_theme() -> None:
    """每个用例后复位主题为暗色，避免用例间主题状态串扰。"""
    yield
    if theme_manager.mode != ThemeMode.DARK:
        theme_manager.set_mode(ThemeMode.DARK)
