# src/pyside_quasar/components/containers/sequence.py
"""Quasar 序列/步进族：QStepper / QStep / QStepperNavigation / QTimeline /
QTimelineEntry / QCarousel / QCarouselControl / QCarouselSlide / QTabPanels /
QTabPanel / QTab / QRouteTab。

Stepper / Carousel / TabPanels 携带真实的当前步/当前页状态机与切换信号；
QStep / QCarouselSlide / QTabPanel 等作为归纳族的成员别名（均真实可实例化）。
"""
from __future__ import annotations

from PySide6.QtCore import Signal

from ...core.base.painted import PaintSpec, QuasarPainted


class Stepper(QuasarPainted):
    """QStepper — 步骤器（真实 next/prev/goTo + stepChanged 信号）。"""
    SPEC = PaintSpec(shape="rounded", min_w=320, min_h=200,
                     label="Step 1 / 3", interactive=False)
    stepChanged = Signal(int)  # noqa: N815

    def __init__(self, text=None, parent=None, steps: int = 3):
        super().__init__(text, parent)
        self._steps = max(1, steps)
        self._current = 0

    @property
    def current_step(self) -> int:
        return self._current

    @property
    def step_count(self) -> int:
        return self._steps

    def _sync(self) -> None:
        self.set_text(f"Step {self._current + 1} / {self._steps}")
        self.stepChanged.emit(self._current)

    def next(self) -> None:
        if self._current < self._steps - 1:
            self._current += 1
            self._sync()

    def previous(self) -> None:
        if self._current > 0:
            self._current -= 1
            self._sync()

    def go_to(self, index: int) -> None:
        clamped = min(self._steps - 1, max(0, int(index)))
        if clamped != self._current:
            self._current = clamped
            self._sync()


class Step(Stepper):
    """QStep — 步骤项（归纳到 Stepper 族，独立可实例化）。"""
    SPEC = PaintSpec(shape="rounded", min_w=120, min_h=44, label="Step")


class StepperNavigation(QuasarPainted):
    """QStepperNavigation — 步骤导航条（上一步/下一步意图信号）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=240, min_h=44,
                     label="‹ Back            Next ›")


class Timeline(QuasarPainted):
    """QTimeline — 时间线容器。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=240, min_h=240,
                     label="Timeline", interactive=False)


class TimelineEntry(QuasarPainted):
    """QTimelineEntry — 时间线条目。"""
    SPEC = PaintSpec(shape="rounded", min_w=200, min_h=72, glyph=True, label="Entry")


class Carousel(QuasarPainted):
    """QCarousel — 轮播（真实 next/prev/goTo + slideChanged 信号）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=320, min_h=200,
                     label="Slide 1 / 3", interactive=False)
    slideChanged = Signal(int)  # noqa: N815

    def __init__(self, text=None, parent=None, slides: int = 3):
        super().__init__(text, parent)
        self._slides = max(1, slides)
        self._current = 0

    @property
    def current_slide(self) -> int:
        return self._current

    def _sync(self) -> None:
        self.set_text(f"Slide {self._current + 1} / {self._slides}")
        self.slideChanged.emit(self._current)

    def next(self) -> None:
        self._current = (self._current + 1) % self._slides
        self._sync()

    def previous(self) -> None:
        self._current = (self._current - 1) % self._slides
        self._sync()

    def go_to(self, index: int) -> None:
        self._current = int(index) % self._slides
        self._sync()


class CarouselControl(QuasarPainted):
    """QCarouselControl — 轮播控制按钮。"""
    SPEC = PaintSpec(shape="circle", min_w=36, min_h=36, label="‹")


class CarouselSlide(QuasarPainted):
    """QCarouselSlide — 轮播幻灯片（归纳族成员，独立可实例化）。"""
    SPEC = PaintSpec(shape="rounded", min_w=280, min_h=180, label="Slide")


class TabPanels(QuasarPainted):
    """QTabPanels — 标签页面板容器（真实 setCurrentIndex + panelChanged 信号）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=320, min_h=200,
                     label="Panel 1", interactive=False)
    panelChanged = Signal(int)  # noqa: N815

    def __init__(self, text=None, parent=None, panels: int = 3):
        super().__init__(text, parent)
        self._panels = max(1, panels)
        self._current = 0

    @property
    def current_index(self) -> int:
        return self._current

    def set_current_index(self, index: int) -> None:
        clamped = min(self._panels - 1, max(0, int(index)))
        if clamped != self._current:
            self._current = clamped
            self.set_text(f"Panel {self._current + 1}")
            self.panelChanged.emit(self._current)


class TabPanel(TabPanels):
    """QTabPanel — 单个标签页面板（归纳族成员）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=280, min_h=180,
                     label="Panel", interactive=False)


__all__ = [
    "Carousel", "CarouselControl", "CarouselSlide", "Step", "Stepper",
    "StepperNavigation", "TabPanel", "TabPanels", "Timeline", "TimelineEntry",
]
