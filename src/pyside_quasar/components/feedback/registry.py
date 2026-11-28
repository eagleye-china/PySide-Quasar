# src/pyside_quasar/components/feedback/registry.py
"""QNotify 服务用的通知队列注册表：真实 FIFO 管理（QObject，非 widget）。"""
from __future__ import annotations

from PySide6.QtCore import QObject, Signal

from .notification import Notification


class NotificationRegistry(QObject):
    """通知注册表：入队/出队/上限裁剪，countChanged 信号真实可用。"""

    countChanged = Signal(int)  # noqa: N815

    def __init__(self, parent=None, limit: int = 5):
        super().__init__(parent)
        self._queue: list[Notification] = []
        self._limit = max(1, limit)

    def push(self, notification: Notification) -> None:
        self._queue.append(notification)
        while len(self._queue) > self._limit:
            self._queue.pop(0)
        self.countChanged.emit(len(self._queue))

    def pop(self) -> Notification | None:
        item = self._queue.pop(0) if self._queue else None
        self.countChanged.emit(len(self._queue))
        return item

    def clear(self) -> None:
        self._queue.clear()
        self.countChanged.emit(0)

    @property
    def count(self) -> int:
        return len(self._queue)


__all__ = ["NotificationRegistry"]
