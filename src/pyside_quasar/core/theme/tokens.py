# src/pyside_quasar/core/theme/tokens.py
"""语义 token 名常量（唯一事实源 = ThemeManager 的 token 表）。

组件只引用这里的常量名，颜色值仍由 theme_manager 按明暗主题动态解析，
避免硬编码色。新增 token 必须先加到 manager.py，再在此登记。
"""
from __future__ import annotations

from enum import Enum


class Token(str, Enum):
    """全部公开语义 token 名（与 ThemeManager._tokens 键逐字一致）。"""

    BACKGROUND = "background"
    SURFACE = "surface"
    BORDER = "border"
    TEXT_PRIMARY = "text_primary"
    TEXT_SECONDARY = "text_secondary"
    HOVER = "hover"
    PRIMARY = "primary"
    NEGATIVE = "negative"
    POSITIVE = "positive"
    WARNING = "warning"
    TEXT_ON_PRIMARY = "text_on_primary"
    ON_SURFACE = "on_surface"


__all__ = ["Token"]
