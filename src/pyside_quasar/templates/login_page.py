# src/pyside_quasar/templates/login_page.py
"""LoginPage — 登录业务模板页（真实装配 Input / Button / Checkbox）。"""
from __future__ import annotations

from ..components.primitives.button import Button
from ..components.primitives.checkbox import Checkbox
from ..components.primitives.input import Input
from .base_page import QuasarPage


class LoginPage(QuasarPage):
    """登录页：账号 / 密码输入框 + 记住我 + 登录按钮。"""

    def __init__(self, parent=None):
        super().__init__(parent, title="Sign in")
        self.username = Input()
        self.username.setPlaceholderText("Username")
        self.password = Input()
        self.password.setPlaceholderText("Password")
        self.remember = Checkbox()
        self.submit = Button("Sign in")
        self.add_widget(self.username)
        self.add_widget(self.password)
        self.add_widget(self.remember)
        self.add_widget(self.submit)


__all__ = ["LoginPage"]
