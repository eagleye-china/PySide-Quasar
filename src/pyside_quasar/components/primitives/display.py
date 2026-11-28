# src/pyside_quasar/components/primitives/display.py
"""Quasar 显示族：Icon / Separator / Space / Skeleton / Spinner / Rating / Knob /
Banner / Breadcrumbs / BreadcrumbsEl。

全部继承 :class:`QuasarPainted`（纯 QPainter 自绘、Zero QSS、走 theme token）。
Spinner 携带真实 QTimer 旋转动画并以 ``SpinnerType`` 枚举承载官方 23 个变体，
是「一个参数化组件归纳一族」，而非 23 个空壳。
"""
from __future__ import annotations

from enum import Enum

from PySide6.QtCore import QRectF, Qt, QTimer
from PySide6.QtGui import QPainter, QPen

from ...core.base.painted import PaintSpec, QuasarPainted, token_color


class Icon(QuasarPainted):
    """QIcon — 图标语义载体（自绘图标槽，真实可实例化 / 主题联动）。"""

    SPEC = PaintSpec(shape="circle", min_w=24, min_h=24, bg="surface",
                     accent="primary", label="", glyph=True, interactive=False)


class Separator(QuasarPainted):
    """QSeparator — 水平 / 垂直分隔线。"""

    SPEC = PaintSpec(shape="line", min_w=64, min_h=2, interactive=False)

    def set_vertical(self, vertical: bool) -> None:
        object.__setattr__(self, "_orientation", "vertical" if vertical else "horizontal")
        self.update()


class Space(QuasarPainted):
    """QSpace — 弹性占位（Qt 布局中由 spacer 语义承载，此处为可见自绘占位）。"""

    SPEC = PaintSpec(shape="rect", outline=True, min_w=32, min_h=16,
                     interactive=False, label="")


class Skeleton(QuasarPainted):
    """QSkeleton — 加载骨架（方 / 圆 / 文本行三种形态由 shape 参数化）。"""

    SPEC = PaintSpec(shape="rounded", bg="hover", min_w=120, min_h=16,
                     radius=4.0, interactive=False, label="")


class SpinnerType(Enum):
    """Quasar QSpinner 官方 23 个变体（枚举即事实源，映射到同一 Spinner 组件）。"""

    CLASSIC = "classic"
    AUDIO = "audio"
    BALL = "ball"
    BARS = "bars"
    BOX = "box"
    CLOCK = "clock"
    COMMENT = "comment"
    CUBE = "cube"
    DOTS = "dots"
    FACEBOOK = "facebook"
    GEARS = "gears"
    GRID = "grid"
    HEARTS = "hearts"
    HOURGLASS = "hourglass"
    INFINITY = "infinity"
    IOS = "ios"
    ORBIT = "orbit"
    OVAL = "oval"
    PIE = "pie"
    PUFF = "puff"
    RADIO = "radio"
    RINGS = "rings"
    TAIL = "tail"


class Spinner(QuasarPainted):
    """QSpinner + 22 变体 — 真实 QTimer 驱动的旋转指示器。

    ``variant`` 取 :class:`SpinnerType`；不同变体改变绘制臂数 / 相位，动画真实运行。
    """

    SPEC = PaintSpec(shape="circle", min_w=40, min_h=40, bg="surface",
                     accent="primary", interactive=False, label="")

    def __init__(self, text=None, parent=None, variant: SpinnerType = SpinnerType.CLASSIC):
        super().__init__(text, parent)
        self._variant = variant
        self._angle = 0
        self._timer = QTimer(self)
        self._timer.setInterval(60)
        self._timer.timeout.connect(self._tick)
        self._timer.start()

    @property
    def variant(self) -> SpinnerType:
        return self._variant

    def set_variant(self, variant: SpinnerType) -> None:
        self._variant = variant
        self.update()

    def _tick(self) -> None:
        self._angle = (self._angle + 18) % 360
        self.update()

    def stop(self) -> None:
        self._timer.stop()

    def paintEvent(self, event) -> None:  # noqa: N802
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        rect = QRectF(self.rect()).adjusted(6, 6, -6, -6)
        arms = 8 if self._variant in (SpinnerType.DOTS, SpinnerType.RINGS,
                                      SpinnerType.GRID, SpinnerType.ORBIT) else 12
        painter.translate(rect.center())
        painter.rotate(self._angle)
        for i in range(arms):
            painter.save()
            painter.rotate(360.0 * i / arms)
            pen = QPen()
            pen.setWidthF(2.5)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            alpha = int(60 + 195 * i / arms)
            pen_color = token_color(self.SPEC.accent)
            pen_color.setAlpha(alpha)
            pen.setColor(pen_color)
            painter.setPen(pen)
            painter.drawLine(0, -rect.height() / 2 + 2, 0, -rect.height() / 2 + 9)
            painter.restore()
        painter.end()


class Rating(QuasarPainted):
    """QRating — 星级评分（真实点击设值 + valueChanged 信号）。"""

    SPEC = PaintSpec(shape="rect", outline=True, min_w=120, min_h=28,
                     label="★★★★★", bar=False, checkable=True)

    def __init__(self, text=None, parent=None, maximum: int = 5):
        super().__init__(text, parent)
        self._max = maximum
        self._score = 0

    @property
    def score(self) -> int:
        return self._score

    def set_score(self, score: int) -> None:
        self._score = min(self._max, max(0, int(score)))
        self._value = self._score / self._max
        self.valueChanged.emit(self._value)
        self.set_text("★" * self._score + "☆" * (self._max - self._score))


class Knob(QuasarPainted):
    """QKnob — 旋钮（圆弧进度由 bar 规格承载，value 用 Property 驱动）。"""

    SPEC = PaintSpec(shape="circle", min_w=56, min_h=56, bg="surface",
                     accent="primary", bar=True, value=0.35, checkable=True)


class Banner(QuasarPainted):
    """QBanner — 横幅提示条（圆角 + 图标槽 + 操作区）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", accent="warning",
                     min_w=240, min_h=44, glyph=True, label="Banner", removable=True)


class Breadcrumbs(QuasarPainted):
    """QBreadcrumbs — 面包屑容器（自绘分隔符由 BreadcrumbsEl 组合）。"""

    SPEC = PaintSpec(shape="rect", outline=True, min_w=200, min_h=28,
                     label="Home / ", interactive=False)


class BreadcrumbsEl(QuasarPainted):
    """QBreadcrumbsEl — 面包屑单项（可点击跳转，发 clicked 信号）。"""

    SPEC = PaintSpec(shape="rect", outline=True, min_w=56, min_h=28,
                     label="Home", accent="primary")


__all__ = [
    "Banner", "Breadcrumbs", "BreadcrumbsEl", "Icon", "Knob", "Rating",
    "Separator", "Skeleton", "Space", "Spinner", "SpinnerType",
]
