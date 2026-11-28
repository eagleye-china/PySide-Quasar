# src/pyside_quasar/layouts/auth_layout.py
"""AuthLayout — 登录/授权页布局壳（居中卡片语义，Zero QSS）。"""
from __future__ import annotations

from ..components.containers.navigation import Page
from ..core.base.painted import PaintSpec, QuasarPainted
from .base_layout import QuasarLayout


class AuthCard(QuasarPainted):
    SPEC = PaintSpec(shape="rounded", min_w=320, min_h=240,
                     label="Sign in", interactive=False)


class AuthLayout(QuasarLayout):
    """真实认证布局：上下弹性留白 + 居中 AuthCard。"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.page = Page()
        self.add_widget(self.page)
        self.card = AuthCard()
        self.add_widget(self.card)
        self.add_stretch(1)


__all__ = ["AuthCard", "AuthLayout"]
