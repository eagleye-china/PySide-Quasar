"""Quasar 风格的输入类基础控件。

包含：
    - Input     单行文本输入
    - Switch    开关（Toggle）
"""

from __future__ import annotations

from PySide6.QtCore import (
    Property,
    QEasingCurve,
    QPropertyAnimation,
    QRectF,
    QSize,
    Qt,
    Signal,
)
from PySide6.QtGui import QColor, QPainter, QPaintEvent
from PySide6.QtWidgets import QLineEdit, QSizePolicy, QWidget

from ...core.theme.palette import Color

__all__ = ["Input", "Switch"]


class Input(QLineEdit):
    """Quasar 风格的文本输入框。"""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("q-input")
        self.setClearButtonEnabled(True)
        self.setMinimumHeight(32)


class Switch(QWidget):
    """开关控件。

    特性：
        - 点击 / 空格键切换
        - 轨道颜色与滑块位置带 QPropertyAnimation 过渡
        - 支持只读 (read_only) 与禁用状态
        - 通过 toggled(bool) 向外发射状态

    用法::

        sw = Switch(checked=True)
        sw.toggled.connect(lambda on: print("switch ->", on))
    """

    toggled = Signal(bool)

    # ---- 颜色常量（全部走品牌色单一源 Color / 语义 token，禁止硬编码）----
    _TRACK_ON = QColor(Color.PRIMARY)
    _TRACK_OFF = QColor(Color.GREY).lighter(115)
    _TRACK_DISABLED = QColor(Color.GREY).lighter(160)
    _KNOB = QColor(Color.WHITE)
    _KNOB_DISABLED = QColor(Color.WHITE).darker(103)

    _TRACK_W = 36
    _TRACK_H = 14
    _KNOB_D = 20
    _MARGIN = 2

    def __init__(
        self,
        parent: QWidget | None = None,
        *,
        checked: bool = False,
        read_only: bool = False,
        duration: int = 160,
    ) -> None:
        super().__init__(parent)
        self.setObjectName("q-switch")
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover, True)

        self._checked = checked
        self._read_only = read_only
        self._hovered = False
        self._pressed = False
        # 归一化滑块位置：0.0 = 关，1.0 = 开
        self._position = 1.0 if checked else 0.0

        self._anim = QPropertyAnimation(self, b"position", self)
        self._anim.setDuration(duration)
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)

    # ------------------------------------------------------------------ API
    def is_checked(self) -> bool:
        return self._checked

    def set_checked(self, checked: bool, *, animate: bool = True) -> None:
        checked = bool(checked)
        if checked == self._checked:
            return
        self._checked = checked
        if animate and self.isVisible():
            self._anim.stop()
            self._anim.setStartValue(self._position)
            self._anim.setEndValue(1.0 if checked else 0.0)
            self._anim.start()
        else:
            self.set_position(1.0 if checked else 0.0)
        self.toggled.emit(checked)

    def toggle(self) -> None:
        if self._read_only or not self.isEnabled():
            return
        self.set_checked(not self._checked)

    # ------------------------------------------------------------- properties
    def _get_position(self) -> float:
        return self._position

    def _set_position(self, value: float) -> None:
        value = max(0.0, min(1.0, float(value)))
        if value != self._position:
            self._position = value
            self.update()

    position = Property(float, _get_position, _set_position)

    # --------------------------------------------------------------- 尺寸
    def sizeHint(self) -> QSize:
        width = self._TRACK_W + self._KNOB_D - self._TRACK_H + self._MARGIN * 2
        return QSize(width, self._KNOB_D + self._MARGIN * 2)

    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    # --------------------------------------------------------------- 绘制
    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        enabled = self.isEnabled()
        w, h = self.width(), self.height()
        cy = h / 2.0

        track_w = min(self._TRACK_W, w)
        track_rect = QRectF((w - track_w) / 2.0, cy - self._TRACK_H / 2.0,
                            track_w, self._TRACK_H)

        # 轨道颜色在开/关之间插值
        if not enabled:
            track_color = self._TRACK_DISABLED
        else:
            track_color = _lerp_color(self._TRACK_OFF, self._TRACK_ON, self._position)
            if self._hovered and not self._read_only:
                track_color = track_color.lighter(106)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(track_color)
        painter.drawRoundedRect(track_rect, self._TRACK_H / 2.0, self._TRACK_H / 2.0)

        # 滑块
        knob_d = self._KNOB_D
        travel = track_rect.width() - knob_d * 0.5  # 滑块可移动的距离
        knob_x = track_rect.left() + knob_d / 2.0 + (travel - knob_d) * self._position
        knob_x = min(max(knob_x, track_rect.left() + knob_d / 2.0),
                     track_rect.right() - knob_d / 2.0)
        knob_rect = QRectF(knob_x - knob_d / 2.0, cy - knob_d / 2.0, knob_d, knob_d)

        # 按下时滑块略放大
        if self._pressed and enabled and not self._read_only:
            hit = knob_rect.adjusted(-1.5, -1.5, 1.5, 1.5)
        else:
            hit = knob_rect

        knob_color = self._KNOB if enabled else self._KNOB_DISABLED
        painter.setBrush(knob_color)
        # 轻微投影，让滑块浮起来
        shadow = QColor(0, 0, 0, 30)
        painter.setPen(shadow)
        painter.drawEllipse(hit.translated(0, 1))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(knob_color)
        painter.drawEllipse(hit)

        # 焦点环
        if self.hasFocus() and enabled:
            ring = QColor(self._TRACK_ON)
            ring.setAlpha(60)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(ring)
            painter.drawEllipse(knob_rect.adjusted(-4, -4, 4, 4))

        painter.end()

    # --------------------------------------------------------------- 交互
    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self._pressed = True
            self.update()
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self._pressed = False
            self.update()
            if self.rect().contains(event.position().toPoint()):
                self.setFocus()
                self.toggle()
        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event) -> None:
        if event.key() in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.toggle()
            event.accept()
            return
        super().keyPressEvent(event)

    def enterEvent(self, event) -> None:
        self._hovered = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:
        self._hovered = False
        self._pressed = False
        self.update()
        super().leaveEvent(event)

    def changeEvent(self, event) -> None:
        # 禁用/启用时刷新外观
        if event.type() == event.Type.EnabledChange:
            self.update()
        super().changeEvent(event)


def _lerp_color(a: QColor, b: QColor, t: float) -> QColor:
    """在两个颜色之间线性插值。"""
    t = max(0.0, min(1.0, t))
    return QColor(
        round(a.red() + (b.red() - a.red()) * t),
        round(a.green() + (b.green() - a.green()) * t),
        round(a.blue() + (b.blue() - a.blue()) * t),
        round(a.alpha() + (b.alpha() - a.alpha()) * t),
    )
