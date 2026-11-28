# src/pyside_quasar/core/events/__init__.py
"""事件层导出：EventBus 单例。"""
from .bus import EventBus, event_bus

__all__ = ["EventBus", "event_bus"]
