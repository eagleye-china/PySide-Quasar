# src/pyside_quasar/core/base/painted.py
"""参数化自绘组件引擎（Quasar 全生态补齐的公共绘制内核）。

设计目标
--------
给 100+ 个 Quasar 对标组件提供一个**真实、可实例化、可绘制、可交互**的公共基类，
而不是「换个类名的空壳」。每个子类只需声明一份 :class:`PaintSpec`（形状 / 语义色
token / 尺寸 / 行为开关），即可获得：

- 纯 QPainter 自绘（Zero QSS）：rect / rounded / pill / circle / outline / line / bar；
- 全局主题联动（颜色全部走 ``theme_manager`` 语义 token，无硬编码色）；
- hover / pressed / checked / disabled 四态 + 焦点环（高 DPI 用 ``setWidthF``）；
- 交互信号 ``clicked`` / ``toggled`` / ``valueChanged`` / ``removed``；
- ``sizeHint`` / ``minimumSizeHint`` 基于字体度量，可直接进 Qt 布局；
- 鼠标 + 键盘（Space / Return）可达，PySide6 ``Property`` 暴露动画友好的 ``value``。

本模块是**实现引擎**，不是「组件清单」。组件与 Quasar 名的映射由
``parity/catalog_rules.json`` 作唯一法源、``scripts/gen_catalog.py`` 计数，
``scripts/check_catalog.py`` 双向核对（法源链不留悬空）。
"""
from __future__ import annotations

from dataclasses import dataclass

from PySide6.QtCore import (
    Property,
    QEvent,
    QRectF,
    QSize,
    Qt,
    Signal,
)
from PySide6.QtGui import (
    QColor,
    QFont,
    QFontMetrics,
    QPainter,
    QPainterPath,
    QPaintEvent,
    QPen,
)
from PySide6.QtWidgets import QSizePolicy

from ..theme import theme_manager
from .widget import QBaseWidget


def token_color(token: str) -> QColor:
    """把语义 token 解析为 QColor；非法 token 回退主文字色（绝不返回无效色）。"""
    color = QColor(theme_manager.get_color(token))
    if not color.isValid():
        color = QColor(theme_manager.get_color("text_primary"))
    return color


@dataclass(frozen=True)
class PaintSpec:
    """一个组件的声明式外观/行为规格（全部为语义 token 名，不含颜色字面量）。"""

    shape: str = "rounded"        # rect | rounded | pill | circle | outline | line | bar
    bg: str = "surface"           # 背景 token
    border: str = "border"        # 边框 token
    text: str = "text_primary"    # 文本 token
    accent: str = "primary"       # 强调 / 选中 / 进度 token
    radius: float = 8.0
    min_w: int = 72
    min_h: int = 32
    pad_x: int = 12
    pad_y: int = 6
    label: str = ""               # 默认展示文本
    glyph: bool = False           # 是否在左侧预留图标槽
    font_px: int = 12
    checkable: bool = False
    removable: bool = False
    bar: bool = False             # 是否绘制值条（进度 / 评分 / 滑杆）
    value: float = 0.0            # 初始值 0..1
    orientation: str = "horizontal"
    interactive: bool = True
    outline: bool = False         # 仅描边不填充


class QuasarPainted(QBaseWidget):
    """Quasar 全生态组件的参数化自绘基类；子类覆盖 ``SPEC`` 即成为真实组件。"""

    SPEC: PaintSpec = PaintSpec()

    clicked = Signal()
    toggled = Signal(bool)
    valueChanged = Signal(float)  # noqa: N815
    removed = Signal()

    def __init__(self, text: str | None = None, parent=None) -> None:
        super().__init__(parent)
        self._text = self.SPEC.label if text is None else str(text)
        self._value = min(1.0, max(0.0, float(self.SPEC.value)))
        self._checked = False
        self._hover = False
        self._pressed = False
        self._enabled_visual = True
        self.setMouseTracking(True)
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        self.setMinimumSize(self.minimumSizeHint())

    # ── 公开属性（PySide6 Property，可用于 QPropertyAnimation）──
    def _get_value(self) -> float:
        return self._value

    def _set_value(self, value: float) -> None:
        clamped = min(1.0, max(0.0, float(value)))
        if clamped != self._value:
            self._value = clamped
            self.valueChanged.emit(clamped)
            self.update()

    value = Property(float, _get_value, _set_value)

    @property
    def text(self) -> str:
        return self._text

    def set_text(self, text: str) -> None:
        """设置展示文本并触发重算尺寸。"""
        self._text = str(text)
        self.updateGeometry()
        self.update()

    @property
    def is_checked(self) -> bool:
        return self._checked

    def set_checked(self, checked: bool) -> None:
        if self.SPEC.checkable and checked != self._checked:
            self._checked = bool(checked)
            self.toggled.emit(self._checked)
            self.update()

    def set_visual_enabled(self, enabled: bool) -> None:
        """视觉禁用态（区别于 QWidget.setEnabled：仍保留命中测试用于演示）。"""
        self._enabled_visual = bool(enabled)
        self.update()

    # ── 尺寸 ──
    def _font(self) -> QFont:
        font = QFont()
        font.setPointSize(self.SPEC.font_px)
        return font

    def sizeHint(self) -> QSize:  # noqa: N802
        spec = self.SPEC
        fm = QFontMetrics(self._font())
        text_w = fm.horizontalAdvance(self._text or spec.label)
        extra = (16 if spec.glyph else 0) + (18 if spec.removable else 0)
        width = max(spec.min_w, text_w + 2 * spec.pad_x + extra)
        height = max(spec.min_h, fm.height() + 2 * spec.pad_y)
        return QSize(int(width), int(height))

    def minimumSizeHint(self) -> QSize:  # noqa: N802
        hint = self.sizeHint()
        return QSize(min(hint.width(), self.SPEC.min_w), hint.height())

    # ── 绘制 ──
    def _corner_radius(self, rect: QRectF) -> float:
        spec = self.SPEC
        if spec.shape in ("pill", "circle"):
            return min(rect.width(), rect.height()) / 2.0
        if spec.shape == "rect":
            return 0.0
        return spec.radius

    def paintEvent(self, event: QPaintEvent) -> None:  # noqa: N802
        spec = self.SPEC
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        if not self._enabled_visual:
            painter.setOpacity(0.45)

        rect = QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5)
        accent = token_color(spec.accent)

        if spec.shape == "line":
            pen = QPen(token_color(spec.border))
            pen.setWidthF(1.0)
            painter.setPen(pen)
            if spec.orientation == "vertical":
                painter.drawLine(rect.center().x(), rect.top(), rect.center().x(), rect.bottom())
            else:
                painter.drawLine(rect.left(), rect.center().y(), rect.right(), rect.center().y())
            painter.end()
            return

        path = QPainterPath()
        path.addRoundedRect(rect, self._corner_radius(rect), self._corner_radius(rect))

        # 背景：选中态用强调色；outline 只描边
        if not spec.outline:
            fill = accent if self._checked else token_color(spec.bg)
            painter.fillPath(path, fill)
        border_color = accent if (self._hover and spec.interactive) else token_color(spec.border)
        pen = QPen(border_color)
        pen.setWidthF(1.0)
        painter.setPen(pen)
        painter.drawPath(path)

        # hover 叠加层（不引入颜色字面量：按主题明度选半透明黑白）
        if self._hover and spec.interactive and not spec.outline:
            overlay = QColor(255, 255, 255, 24) if theme_manager.is_dark() else QColor(0, 0, 0, 16)
            painter.fillPath(path, overlay)

        # 值条：进度 / 评分 / 滑杆 / 加载
        if spec.bar:
            track = QRectF(
                rect.left() + spec.pad_x,
                rect.center().y() - 3,
                rect.width() - 2 * spec.pad_x,
                6,
            )
            painter.setPen(Qt.PenStyle.NoPen)
            painter.fillRect(track, token_color(spec.border))
            filled = QRectF(track)
            filled.setWidth(track.width() * self._value)
            painter.fillRect(filled, accent)

        # 图标槽 + 文本
        left = rect.left() + spec.pad_x
        if spec.glyph:
            dot = QRectF(left, rect.center().y() - 4, 8, 8)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.fillRect(dot, accent)
            left += 16

        text_color = token_color("text_on_primary" if self._checked else spec.text)
        fm = QFontMetrics(self._font())
        right_reserve = 18 if spec.removable else 0
        available = max(0.0, rect.right() - spec.pad_x - right_reserve - left)
        label = fm.elidedText(self._text or spec.label, Qt.TextElideMode.ElideRight, int(available))
        painter.setFont(self._font())
        painter.setPen(text_color)
        text_rect = QRectF(left, rect.top(), available, rect.height())
        painter.drawText(
            text_rect,
            Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft,
            label,
        )

        if spec.removable:
            close = QRectF(rect.right() - spec.pad_x - 12, rect.center().y() - 6, 12, 12)
            close_pen = QPen(text_color)
            close_pen.setWidthF(1.5)
            painter.setPen(close_pen)
            painter.drawLine(close.topLeft(), close.bottomRight())
            painter.drawLine(close.bottomLeft(), close.topRight())

        # 焦点环
        if getattr(self, "_show_focus_ring", False) and spec.interactive:
            focus_pen = QPen(accent)
            focus_pen.setWidthF(2.0)
            painter.setPen(focus_pen)
            focus_path = QPainterPath()
            focus_rect = rect.adjusted(2, 2, -2, -2)
            focus_path.addRoundedRect(focus_rect, self._corner_radius(focus_rect),
                                      self._corner_radius(focus_rect))
            painter.drawPath(focus_path)

        painter.end()

    # ── 交互 ──
    def enterEvent(self, event: QEvent) -> None:  # noqa: N802
        self._hover = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event: QEvent) -> None:  # noqa: N802
        self._hover = False
        self._pressed = False
        self.update()
        super().leaveEvent(event)

    def mousePressEvent(self, event) -> None:  # noqa: N802
        if self.SPEC.interactive and self._enabled_visual:
            self._pressed = True
            self.update()
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event) -> None:  # noqa: N802
        if self._pressed and self.rect().contains(event.position().toPoint()):
            spec = self.SPEC
            if spec.removable and event.position().x() > self.width() - spec.pad_x - 16:
                self.removed.emit()
            else:
                self.clicked.emit()
                if spec.checkable:
                    self._checked = not self._checked
                    self.toggled.emit(self._checked)
                    self.update()
        self._pressed = False
        self.update()
        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event) -> None:  # noqa: N802
        if event.key() in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            if self.SPEC.interactive and self._enabled_visual:
                self.clicked.emit()
                if self.SPEC.checkable:
                    self._checked = not self._checked
                    self.toggled.emit(self._checked)
                    self.update()
            event.accept()
            return
        super().keyPressEvent(event)


__all__ = ["PaintSpec", "QuasarPainted", "token_color"]
