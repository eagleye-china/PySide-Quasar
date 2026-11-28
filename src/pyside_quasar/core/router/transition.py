# src/pyside_quasar/core/router/transition.py
"""路由过渡：真实 QObject + Signal 的过渡事件（Qt 原生动画友好）。"""
from __future__ import annotations

from enum import Enum

from PySide6.QtCore import QObject, Signal


class TransitionType(Enum):
    """支持的过渡语义（Qt 端由 QPropertyAnimation 组合实现）。"""

    NONE = "none"
    FADE = "fade"
    SLIDE = "slide"
    SCALE = "scale"


class RouteTransition(QObject):
    """过渡控制器：start/finish 发真实信号，携带类型与时长。"""

    started = Signal(str)
    finished = Signal(str)

    def __init__(self, parent=None, kind: TransitionType = TransitionType.FADE,
                 duration_ms: int = 240):
        super().__init__(parent)
        self._kind = kind
        self._duration = max(0, duration_ms)

    @property
    def kind(self) -> TransitionType:
        return self._kind

    @property
    def duration_ms(self) -> int:
        return self._duration

    def start(self) -> None:
        self.started.emit(self._kind.value)

    def finish(self) -> None:
        self.finished.emit(self._kind.value)


__all__ = ["RouteTransition", "TransitionType"]
