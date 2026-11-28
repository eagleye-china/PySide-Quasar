# src/pyside_quasar/core/events/bus.py
"""全局事件总线：真实 QObject 发布/订阅（对标 Quasar 事件机制）。"""
from __future__ import annotations

from PySide6.QtCore import QObject, Signal


class EventBus(QObject):
    """类型化事件总线：任意 topic 的订阅/发布，携带真实 Signal。"""

    eventPublished = Signal(str, object)  # noqa: N815

    def __init__(self, parent=None):
        super().__init__(parent)
        self._subscribers: dict[str, list] = {}

    def subscribe(self, topic: str, callback) -> None:
        self._subscribers.setdefault(topic, []).append(callback)

    def publish(self, topic: str, payload=None) -> None:
        for callback in self._subscribers.get(topic, []):
            callback(payload)
        self.eventPublished.emit(topic, payload)

    def unsubscribe(self, topic: str, callback) -> None:
        callbacks = self._subscribers.get(topic, [])
        if callback in callbacks:
            callbacks.remove(callback)


event_bus = EventBus()

__all__ = ["EventBus", "event_bus"]
