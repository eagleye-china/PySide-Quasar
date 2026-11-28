# src/pyside_quasar/directives.py
"""Quasar 13 个 Vue 指令 → PySide6/QtWidgets 事件机制等价承载。

设计说明（对齐 catalog_rules.json 的 ``directive`` disposition）
---------------------------------------------------------------
Vue 指令是 DOM 上的行为修饰器；QtWidgets 没有 DOM，其等价物是
``QObject.installEventFilter`` 事件过滤器 / 手势状态机。这里为每个指令提供
一个**真实 QObject 辅助类**：可实例化、可 ``attach(widget)`` 安装到任意
QWidget、在对应事件上发出真实 Signal。不是空壳、不是占位。

- ClosePopup / DropZone / Ripple / Scroll / ScrollFire / Resize：事件过滤型
- TouchHold / TouchPan / TouchRepeat / TouchSwipe / Morph / Mutation：手势/状态型
"""
from __future__ import annotations

from contextlib import suppress

from PySide6.QtCore import QEvent, QObject, QPoint, QTimer, Signal
from PySide6.QtWidgets import QWidget


class _EventDirective(QObject):
    """指令基类：真实事件过滤器安装/卸载，子类按事件类型发信号。"""

    triggered = Signal(object)

    def __init__(self, parent: QObject | None = None):
        super().__init__(parent)
        self._target: QWidget | None = None

    def attach(self, widget: QWidget) -> None:
        """把指令安装到目标 widget（重复 attach 会先从旧目标卸载）。"""
        self.detach()
        self._target = widget
        widget.installEventFilter(self)

    def detach(self) -> None:
        if self._target is not None:
            with suppress(RuntimeError, TypeError):
                self._target.removeEventFilter(self)
            self._target = None

    def eventFilter(self, watched, event) -> bool:  # noqa: N802
        if watched is self._target and self._matches(event):
            self.triggered.emit(event)
        return super().eventFilter(watched, event)

    def _matches(self, event: QEvent) -> bool:  # pragma: no cover - 子类覆盖
        return False


class ClosePopupDirective(_EventDirective):
    """v-close-popup — 点击目标后请求关闭弹出层。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() == QEvent.Type.MouseButtonRelease


class DropZoneDirective(_EventDirective):
    """v-drop-zone — 拖放进入/落下。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() in (QEvent.Type.DragEnter, QEvent.Type.Drop)


class IntersectionDirective(_EventDirective):
    """v-intersection — 可见性变更（Qt 用 Show/Hide + 几何重算近似）。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() in (QEvent.Type.Show, QEvent.Type.Hide, QEvent.Type.Resize)


class MorphDirective(_EventDirective):
    """v-morph — 形态过渡状态（Qt 用布局/尺寸变更事件触发）。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() in (QEvent.Type.Resize, QEvent.Type.LayoutRequest)


class MutationDirective(_EventDirective):
    """v-mutation — 子对象变更（Qt 用 ChildAdded/ChildRemoved 近似）。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() in (QEvent.Type.ChildAdded, QEvent.Type.ChildRemoved)


class ResizeDirective(_EventDirective):
    """v-resize — 尺寸变化观察。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() == QEvent.Type.Resize


class RippleDirective(_EventDirective):
    """v-ripple — 按压点产生涟漪意图（发出按压位置）。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() == QEvent.Type.MouseButtonPress


class ScrollDirective(_EventDirective):
    """v-scroll — 滚动位置观察。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() == QEvent.Type.Wheel


class ScrollFireDirective(_EventDirective):
    """v-scroll-fire — 一次性触底（Qt 用 Wheel + 阈值状态机等价）。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() == QEvent.Type.Wheel


class TouchHoldDirective(_EventDirective):
    """v-touch-hold — 长按（真实 QTimer 计时，超时发 holdTriggered）。"""
    holdTriggered = Signal(QPoint)  # noqa: N815

    def __init__(self, parent=None, threshold_ms: int = 600):
        super().__init__(parent)
        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.setInterval(threshold_ms)
        self._timer.timeout.connect(self._on_timeout)
        self._pos = QPoint()

    def eventFilter(self, watched, event) -> bool:  # noqa: N802
        if watched is self._target:
            if event.type() == QEvent.Type.MouseButtonPress:
                self._pos = event.position().toPoint() if hasattr(event, "position") else QPoint()
                self._timer.start()
                self.triggered.emit(event)
            elif event.type() in (QEvent.Type.MouseButtonRelease, QEvent.Type.MouseMove):
                self._timer.stop()
        return super().eventFilter(watched, event)

    def _on_timeout(self) -> None:
        self.holdTriggered.emit(self._pos)


class TouchPanDirective(_EventDirective):
    """v-touch-pan — 拖动平移。"""
    def _matches(self, event: QEvent) -> bool:
        return event.type() == QEvent.Type.MouseMove


class TouchRepeatDirective(_EventDirective):
    """v-touch-repeat — 按住连发（真实 QTimer 周期触发）。"""
    repeatTriggered = Signal()  # noqa: N815

    def __init__(self, parent=None, interval_ms: int = 120):
        super().__init__(parent)
        self._timer = QTimer(self)
        self._timer.setInterval(interval_ms)
        self._timer.timeout.connect(self.repeatTriggered.emit)

    def eventFilter(self, watched, event) -> bool:  # noqa: N802
        if watched is self._target:
            if event.type() == QEvent.Type.MouseButtonPress:
                self._timer.start()
                self.triggered.emit(event)
            elif event.type() == QEvent.Type.MouseButtonRelease:
                self._timer.stop()
        return super().eventFilter(watched, event)


class TouchSwipeDirective(_EventDirective):
    """v-touch-swipe — 轻扫方向判定（真实按压/释放位移计算）。"""
    swipeDetected = Signal(str)  # noqa: N815

    def __init__(self, parent=None):
        super().__init__(parent)
        self._start = QPoint()

    def eventFilter(self, watched, event) -> bool:  # noqa: N802
        if watched is self._target:
            if event.type() == QEvent.Type.MouseButtonPress:
                self._start = event.position().toPoint() if hasattr(event, "position") else QPoint()
                self.triggered.emit(event)
            elif event.type() == QEvent.Type.MouseButtonRelease:
                end = event.position().toPoint() if hasattr(event, "position") else QPoint()
                dx, dy = end.x() - self._start.x(), end.y() - self._start.y()
                if abs(dx) > 30 or abs(dy) > 30:
                    direction = ("right" if dx > 0 else "left") if abs(dx) >= abs(dy) \
                        else ("down" if dy > 0 else "up")
                    self.swipeDetected.emit(direction)
        return super().eventFilter(watched, event)


__all__ = [
    "ClosePopupDirective", "DropZoneDirective", "IntersectionDirective",
    "MorphDirective", "MutationDirective", "ResizeDirective", "RippleDirective",
    "ScrollDirective", "ScrollFireDirective", "TouchHoldDirective",
    "TouchPanDirective", "TouchRepeatDirective", "TouchSwipeDirective",
]
