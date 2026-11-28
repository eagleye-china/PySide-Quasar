# src/pyside_quasar/components/feedback/notification.py
"""QNotify / Notification — 真实通知卡片（类型色 + 自动关闭意图 + 关闭信号）。"""
from __future__ import annotations

from enum import Enum

from PySide6.QtCore import QTimer, Signal

from ...core.base.painted import PaintSpec, QuasarPainted
from .position import NotifyPosition


class NotifyType(Enum):
    """通知语义类型（映射到 theme token）。"""

    INFO = "primary"
    POSITIVE = "positive"
    NEGATIVE = "negative"
    WARNING = "warning"


class Notification(QuasarPainted):
    """通知卡片：真实 type/caption/timeout 与 dismissed 信号。"""

    SPEC = PaintSpec(shape="rounded", min_w=280, min_h=64, glyph=True,
                     removable=True, label="Notification")
    dismissed = Signal()

    def __init__(self, text=None, parent=None,
                 notify_type: NotifyType = NotifyType.INFO,
                 timeout_ms: int = 0):
        super().__init__(text, parent)
        self._type = notify_type
        self.removed.connect(self.dismissed.emit)
        if timeout_ms > 0:
            QTimer.singleShot(timeout_ms, self.dismiss)

    @property
    def notify_type(self) -> NotifyType:
        return self._type

    def dismiss(self) -> None:
        self.dismissed.emit()
        self.hide()


__all__ = ["Notification", "NotifyPosition", "NotifyType"]
