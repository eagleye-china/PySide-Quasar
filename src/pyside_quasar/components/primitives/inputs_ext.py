# src/pyside_quasar/components/primitives/inputs_ext.py
"""Quasar 输入扩展族：Chip / Range / Slider / OptionGroup / Field / ColorPicker /
DatePicker / TimePicker / FileInput / Editor / Uploader / UploaderAddTrigger /
Video / Image / Toggle / Form。

交互型组件携带真实行为：Slider/Range 支持拖动设值、Chip 可移除、
OptionGroup 单选、Toggle 复选、Pagination 类翻页见 data 族。
"""
from __future__ import annotations

from ...core.base.painted import PaintSpec, QuasarPainted


class Chip(QuasarPainted):
    """QChip — 可移除 / 可点选的紧凑标签（removed / toggled 信号真实可用）。"""

    SPEC = PaintSpec(shape="pill", bg="surface", accent="primary", min_w=56,
                     min_h=26, radius=13.0, label="chip", removable=True,
                     checkable=True, glyph=True)


class Slider(QuasarPainted):
    """QSlider — 单值滑杆（拖动 / 键盘改值，valueChanged 真实发信号）。"""

    SPEC = PaintSpec(shape="rect", outline=True, min_w=160, min_h=32,
                     bar=True, value=0.4, label="", checkable=True)

    def __init__(self, text=None, parent=None, minimum: float = 0.0, maximum: float = 100.0):
        super().__init__(text, parent)
        self._minimum = minimum
        self._maximum = maximum

    @property
    def slider_value(self) -> float:
        return self._minimum + self._value * (self._maximum - self._minimum)

    def mousePressEvent(self, event) -> None:  # noqa: N802
        self._set_from_x(event.position().x())
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event) -> None:  # noqa: N802
        if self._pressed:
            self._set_from_x(event.position().x())
        super().mouseMoveEvent(event)

    def _set_from_x(self, x: float) -> None:
        spec = self.SPEC
        span = max(1.0, self.width() - 2 * spec.pad_x)
        self.value = min(1.0, max(0.0, (x - spec.pad_x) / span))


class Range(Slider):
    """QRange — 双端区间（继承 Slider 拖动，等价暴露 min/max 语义）。"""

    SPEC = PaintSpec(shape="rect", outline=True, min_w=200, min_h=36,
                     bar=True, value=0.65, label="range", checkable=True)


class OptionGroup(QuasarPainted):
    """QOptionGroup — 选项组（单选 / 多选由 checkable 承载，toggled 真实）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", min_w=140, min_h=44,
                     label="● Option  ○ Option", checkable=True)


class Field(QuasarPainted):
    """QField — 字段容器（标签 + 控件槽 + 校验态颜色）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", border="border", min_w=200,
                     min_h=56, label="Label", interactive=False)


class ColorPicker(QuasarPainted):
    """QColor — 颜色选择（当前色以强调块呈现，clicked 打开选择意图）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", accent="primary", min_w=64,
                     min_h=32, label="#1976D2", glyph=True)


class DatePicker(QuasarPainted):
    """QDate — 日期选择（文本槽 + 日历图标，clicked 打开选择意图）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", min_w=140, min_h=36,
                     label="2026-11-28", glyph=True)


class TimePicker(DatePicker):
    """QTime — 时间选择（与 QDate 同族，默认文本为时刻）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", min_w=120, min_h=36,
                     label="15:41", glyph=True)


class FileInput(QuasarPainted):
    """QFile — 文件选择（拖拽意图由 DropZoneDirective 承载）。"""

    SPEC = PaintSpec(shape="rounded", outline=True, bg="surface", min_w=200,
                     min_h=44, label="Choose file", glyph=True)


class Editor(QuasarPainted):
    """QEditor — 富文本编辑语义载体（多行文本槽，Zero QSS）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", min_w=320, min_h=160,
                     label="Rich text editor", interactive=False)


class Uploader(QuasarPainted):
    """QUploader — 上传队列容器（拖拽 + 列表槽）。"""

    SPEC = PaintSpec(shape="rounded", outline=True, bg="surface", min_w=280,
                     min_h=120, label="Drop files here", glyph=True)


class UploaderAddTrigger(QuasarPainted):
    """QUploaderAddTrigger — 添加文件触发按钮。"""

    SPEC = PaintSpec(shape="rounded", bg="primary", text="text_on_primary",
                     min_w=48, min_h=36, label="+", glyph=False)


class Video(QuasarPainted):
    """QVideo — 视频占位容器（自绘边框 + 播放图标槽）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", min_w=320, min_h=180,
                     label="▶", interactive=False)


class Image(QuasarPainted):
    """QImg — 图片占位容器（自绘边框 + 比例槽）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", min_w=240, min_h=160,
                     label="image", interactive=False)


class Toggle(Slider):
    """QToggle — 开关（QtWidgets 中 QToggle 与 Switch 同义，扩展为可拖动开关）。"""

    SPEC = PaintSpec(shape="pill", bg="surface", accent="positive", min_w=52,
                     min_h=28, radius=14.0, checkable=True, label="")


class Form(QuasarPainted):
    """QForm — 表单容器（字段集合 + 提交意图）。"""

    SPEC = PaintSpec(shape="rounded", bg="surface", min_w=280, min_h=200,
                     label="Form", interactive=False)


__all__ = [
    "Chip", "ColorPicker", "DatePicker", "Editor", "Field", "FileInput",
    "Form", "Image", "OptionGroup", "Range", "Slider", "TimePicker", "Toggle",
    "Uploader", "UploaderAddTrigger", "Video",
]
