"""Switch 开关组件。

纯 QPainter 自绘，高 DPI 适配，支持平滑动画与主题自适应。
"""

from __future__ import annotations

from PySide6.QtCore import (
    Property,
    QEasingCurve,
    QPointF,
    QPropertyAnimation,
    QRectF,
    QSize,
    Qt,
    Signal,
)
from PySide6.QtGui import QColor, QFocusEvent, QPainter, QPen
from PySide6.QtWidgets import QWidget

# ✅ 接入框架基类与主题引擎
from ...core.base import QBaseWidget, theme_manager

__all__ = ["Switch"]


class Switch(QBaseWidget):
    """Material 风格的开关控件。"""

    toggled = Signal(bool)
    changed = Signal(bool)
    clicked = Signal()

    # ----- 尺寸常量 -----------------------------------------------------
    _TRACK_W = 44
    _TRACK_H = 24
    _KNOB_MARGIN = 3
    _LABEL_SPACING = 10
    _FONT_SIZE = 14  # 像素大小

    def __init__(
            self,
            checked: bool = False,
            label: str = "",
            parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self._checked: bool = bool(checked)
        self._label: str = label
        self._hovered: bool = False
        self._pressed: bool = False
        self._show_focus_ring: bool = False

        # 动画
        self._position: float = 1.0 if self._checked else 0.0
        self._anim = QPropertyAnimation(self, b"position", self)
        self._anim.setDuration(180)
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)

        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover, True)

    # ------------------------------------------------------------------
    # Qt 属性
    # ------------------------------------------------------------------
    def _get_position(self) -> float:
        return self._position

    def _set_position(self, value: float) -> None:
        self._position = max(0.0, min(1.0, float(value)))
        self.update()

    position = Property(float, _get_position, _set_position)

    # ------------------------------------------------------------------
    # 对外 API
    # ------------------------------------------------------------------
    def isChecked(self) -> bool:
        return self._checked

    def setChecked(self, checked: bool) -> None:
        checked = bool(checked)
        if checked == self._checked:
            return
        self._checked = checked
        self._anim.stop()
        if self.isVisible():
            self._anim.setStartValue(self._position)
            self._anim.setEndValue(1.0 if checked else 0.0)
            self._anim.start()
        else:
            self._set_position(1.0 if checked else 0.0)
        self.toggled.emit(self._checked)
        self.changed.emit(self._checked)

    def toggle(self) -> None:
        self.setChecked(not self._checked)

    def label(self) -> str:
        return self._label

    def setLabel(self, text: str) -> None:
        if text == self._label:
            return
        self._label = text
        self.updateGeometry()
        self.update()

    def text(self) -> str:
        return self._label

    def setText(self, text: str) -> None:
        self.setLabel(text)

    # ------------------------------------------------------------------
    # 内部工具
    # ------------------------------------------------------------------
    def _blend(self, a: QColor, b: QColor, t: float) -> QColor:
        t = max(0.0, min(1.0, t))
        return QColor(
            round(a.red() + (b.red() - a.red()) * t),
            round(a.green() + (b.green() - a.green()) * t),
            round(a.blue() + (b.blue() - a.blue()) * t),
            round(a.alpha() + (b.alpha() - a.alpha()) * t),
        )

    def _track_rect(self) -> QRectF:
        # ✅ 修复：左侧留出 2px 给焦点环，防止被裁剪
        height = self.height()
        top = (height - self._TRACK_H) / 2.0
        return QRectF(2.0, top, float(self._TRACK_W), float(self._TRACK_H))

    def _knob_radius(self) -> float:
        return (self._TRACK_H - 2 * self._KNOB_MARGIN) / 2.0

    # ------------------------------------------------------------------
    # 尺寸
    # ------------------------------------------------------------------
    def sizeHint(self) -> QSize:
        # ✅ 修复：宽度加上 4px 余量（左侧 2，右侧 2）
        width = self._TRACK_W + 4
        if self._label:
            metrics = self.fontMetrics()
            width += self._LABEL_SPACING + metrics.horizontalAdvance(self._label)
        height = max(self._TRACK_H, self.fontMetrics().height()) + 4
        return QSize(int(width), int(height))

    # ------------------------------------------------------------------
    # 事件
    # ------------------------------------------------------------------
    def enterEvent(self, event) -> None:
        self._hovered = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:
        self._hovered = False
        self._pressed = False
        self.update()
        super().leaveEvent(event)

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton and self.isEnabled():
            self._pressed = True
            self.update()
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event) -> None:
        if (event.button() == Qt.MouseButton.LeftButton and self._pressed and self.isEnabled()):
            self._pressed = False
            inside = self.rect().contains(event.position().toPoint())
            self.update()
            if inside:
                self.clicked.emit()
                self.toggle()
            event.accept()
            return
        self._pressed = False
        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event) -> None:
        if event.key() in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            if self.isEnabled():
                self.clicked.emit()
                self.toggle()
            event.accept()
            return
        super().keyPressEvent(event)

    def focusInEvent(self, event: QFocusEvent) -> None:
        # ✅ 修复：只有 Tab 键切入时才显示焦点环
        self._show_focus_ring = (event.reason() == Qt.FocusReason.TabFocusReason)
        self.update()
        super().focusInEvent(event)

    def focusOutEvent(self, event: QFocusEvent) -> None:
        self._show_focus_ring = False
        self.update()
        super().focusOutEvent(event)

    # ------------------------------------------------------------------
    # 绘制
    # ------------------------------------------------------------------
    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing, True)

        enabled = self.isEnabled()
        t = self._position

        track_rect = self._track_rect()

        # ✅ 接入主题引擎
        track_on = QColor(theme_manager.get_color("primary"))
        track_off = QColor(theme_manager.get_color("border"))
        knob_color = QColor(theme_manager.get_color("surface"))
        label_color = QColor(theme_manager.get_color("text_primary"))
        disabled_color = QColor(theme_manager.get_color("disabled"))

        # 轨道颜色渐变
        if enabled:
            current_track = self._blend(track_off, track_on, t)
        else:
            base = self._blend(track_off, track_on, t)
            current_track = self._blend(base, disabled_color, 0.5)

        # 悬停光晕
        if self._hovered and enabled:
            halo = QColor(current_track)
            halo.setAlpha(40)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(halo)
            halo_rect = track_rect.adjusted(-2, -2, 2, 2)
            painter.drawRoundedRect(halo_rect, halo_rect.height() / 2.0, halo_rect.height() / 2.0)

        # 画轨道
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(current_track)
        radius = track_rect.height() / 2.0
        painter.drawRoundedRect(track_rect, radius, radius)

        # 画滑块
        knob_r = self._knob_radius()
        if self._pressed and enabled:
            knob_r *= 1.05
        travel_start = track_rect.left() + self._KNOB_MARGIN + knob_r
        travel_end = track_rect.right() - self._KNOB_MARGIN - knob_r
        center_x = travel_start + (travel_end - travel_start) * t
        center_y = track_rect.center().y()

        # 滑块阴影
        painter.setBrush(QColor(0, 0, 0, 40))
        painter.drawEllipse(QPointF(center_x, center_y + 1.5), knob_r, knob_r)

        if not enabled:
            knob_color = self._blend(knob_color, disabled_color, 0.5)
        painter.setBrush(knob_color)
        painter.drawEllipse(QPointF(center_x, center_y), knob_r, knob_r)

        # 焦点环
        if self._show_focus_ring and self.hasFocus() and enabled:
            focus_color = QColor(track_on)
            focus_color.setAlpha(150)
            focus_pen = QPen(focus_color)
            focus_pen.setWidthF(2.0)
            painter.setPen(focus_pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            focus_rect = track_rect.adjusted(-1.5, -1.5, 1.5, 1.5)
            painter.drawRoundedRect(focus_rect, focus_rect.height() / 2.0, focus_rect.height() / 2.0)

        # 文字标签
        if self._label:
            color = label_color if enabled else disabled_color
            painter.setPen(QPen(color))
            font = self.font()
            font.setPixelSize(self._FONT_SIZE)  # ✅ 强制使用像素大小
            painter.setFont(font)

            text_left = track_rect.right() + self._LABEL_SPACING
            text_rect = QRectF(text_left, 0.0, self.width() - text_left, float(self.height()))
            painter.drawText(text_rect, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, self._label)

        painter.end()
