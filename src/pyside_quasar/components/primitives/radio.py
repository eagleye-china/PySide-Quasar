# quasar/components/radio.py
"""
pyside_quasar.components.radio
===============================
企业级单选框 (对标 Quasar QRadio)
v1.0 Final

设计说明
────────
本组件复用 Checkbox 的动画骨架：
    · 使用 PySide6 的 ``Property(float)`` 暴露 ``progress``，由
      ``QPropertyAnimation`` 驱动，严禁使用 Python 内置 @property。
    · 参考对勾“分段插值生长”的思路，Radio 的 progress 同样被切分为
      两个阶段（0.0~0.5 / 0.5~1.0），分别驱动：
        阶段一：外环被激活色填充（描边环 → 实心圆）
        阶段二：内部对比色圆点按比例弹出（半径随进度生长）
    · 全部 QPainter 自绘，无任何 QSS。
    · 主题通过 theme_manager.themeChanged 实时接入。
    · 高 DPI：所有画笔使用 setWidthF，字号使用 setPixelSize，
      图元按逻辑坐标绘制，交由 Qt 处理设备像素比，禁止硬除 dpr。
"""

from enum import Enum
from typing import Optional, Union

from PySide6.QtCore import (
    Qt, QPropertyAnimation, Property, QEasingCurve, Signal,
    QRectF, QPointF, QSize,
)
from PySide6.QtGui import (
    QPainter, QColor, QPainterPath, QFont, QFontMetrics, QIcon, QPen,
)

from ...core.base import QBaseWidget
from ...core.base import QuasarWidgetMixin
from ...core.theme import theme_manager, ThemeMode
from ...core.theme.contrast import get_contrast_color
from ...core.theme.palette import Color


# ───────────────────────────── 枚举 ─────────────────────────────
class RadioSize(Enum):
    XS = 16
    SM = 18
    MD = 20
    LG = 24
    XL = 28


_SIZE_MAP: dict[str, int] = {
    "xs": RadioSize.XS.value,
    "sm": RadioSize.SM.value,
    "md": RadioSize.MD.value,
    "lg": RadioSize.LG.value,
    "xl": RadioSize.XL.value,
}


# export-ignore
class _RadioGroup:
    """
    轻量互斥组。

    仅依赖 weakref 维护同一组的兄弟节点，避免组件持有强引用
    造成内存泄漏；被销毁的成员会在下一次同步时自动剔除。
    """

    def __init__(self) -> None:
        import weakref
        self._members: "weakref.WeakSet[Radio]" = weakref.WeakSet()

    def add(self, radio: "Radio") -> None:
        self._members.add(radio)

    def remove(self, radio: "Radio") -> None:
        self._members.discard(radio)

    def sync(self, source: "Radio") -> None:
        """将组内除 source 之外的成员全部置为未选中。"""
        for member in list(self._members):
            if member is source:
                continue
            if member.isChecked():
                member.setChecked(False, emit_signal=False)


# ───────────────────────────── 主体 ─────────────────────────────
class Radio(QBaseWidget, QuasarWidgetMixin):
    """
    企业级单选框。

    支持：单选互斥组、自定义图标、主题自适应、键盘焦点环、
    无障碍支持。选中动画参考 Checkbox 的分段插值生长逻辑。
    """

    toggled = Signal(bool)

    _FOCUS_RING_WIDTH: float = 2.0
    _FOCUS_RING_OFFSET: float = 2.5

    # ── 构建 ──
    def __init__(
            self,
            text: str = "",
            checked: bool = False,
            color: str = Color.PRIMARY,
            keep_color: bool = False,
            left_label: bool = False,
            dense: bool = False,
            size: Union[int, str, RadioSize] = RadioSize.MD,
            dark: bool = True,
            disabled: bool = False,
            checked_icon: Optional[Union[str, QIcon]] = None,
            unchecked_icon: Optional[Union[str, QIcon]] = None,
            group: Optional[_RadioGroup] = None,
            parent=None,
    ) -> None:
        super().__init__(parent)

        # 字段初始化
        self._text: str = text or ""
        self._color: QColor = QColor(color)
        self._keep_color: bool = keep_color
        self._left_label: bool = left_label
        self._dense: bool = dense
        self._dark: bool = dark
        self._disabled: bool = bool(disabled)
        self._hovered: bool = False
        self._show_focus_ring: bool = False

        # 尺寸解析
        self._box_size: int = self._resolve_size(size)

        # 图标
        self._checked_icon: Optional[QIcon] = self._coerce_icon(checked_icon)
        self._unchecked_icon: Optional[QIcon] = self._coerce_icon(unchecked_icon)

        # 互斥组
        self._group: Optional[_RadioGroup] = group
        self._group_self_owned: bool = False
        if self._group is None:
            self._group = _RadioGroup()
            self._group_self_owned = True
        self._group.add(self)

        # 状态
        self._checked: bool = bool(checked)
        self._progress: float = 1.0 if checked else 0.0

        # 字体（像素字号，严禁硬除 dpr）
        font = QFont("Microsoft YaHei")
        font.setPixelSize(14 if dense else 16)
        self.setFont(font)

        self._update_geometry()

        # 动画（Property 驱动）
        self._anim: QPropertyAnimation = QPropertyAnimation(self, b"progress", self)
        self._anim.setDuration(200 if not dense else 150)
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)

        # 交互属性
        self.setCursor(
            Qt.CursorShape.PointingHandCursor if not disabled else Qt.CursorShape.ArrowCursor
        )
        self.setFocusPolicy(
            Qt.FocusPolicy.StrongFocus if not disabled else Qt.FocusPolicy.NoFocus
        )
        self.setEnabled(not disabled)
        self.setAccessibleName(
            self._text.strip() if self._text.strip() else "Radio"
        )

        # 主题接入
        try:
            theme_manager.themeChanged.disconnect(self._on_theme_changed)
        except (RuntimeError, TypeError):
            pass
        # noinspection PyUnresolvedReferences
        theme_manager.themeChanged.connect(self._on_theme_changed)

    # ── 动态尺寸属性 ──
    @property
    def _edge(self) -> int:
        return 2 if self._dense else 4

    @property
    def _gap(self) -> int:
        return 8 if self._dense else 12

    # ── Qt 动画属性（必须是 Property，不能用 Python 内置 property） ──
    @Property(float)
    def progress(self) -> float:
        """0.0 = 完全未选中，1.0 = 完全选中。"""
        return self._progress

    @progress.setter
    def progress(self, val: float) -> None:
        self._progress = max(0.0, min(1.0, val))
        self.update()

    # ── Public API ──
    def isChecked(self) -> bool:  # noqa: N802  (对齐 Qt 命名风格)
        return self._checked

    def setChecked(self, checked: bool, emit_signal: bool = True) -> None:  # noqa: N802
        """
        设置选中状态。

        :param checked: 目标状态
        :param emit_signal: 是否派发 toggled 信号（组内互斥同步时传 False）
        """
        if self._checked == checked:
            return

        self._checked = checked

        # 加入互斥组：选中时清空兄弟节点
        if checked and self._group is not None:
            self._group.sync(self)

        # 动画：从当前进度过渡
        self._anim.stop()
        self._anim.setStartValue(self._progress)
        self._anim.setEndValue(1.0 if checked else 0.0)
        self._anim.start()

        if emit_signal:
            self.toggled.emit(checked)

    def toggle(self) -> None:
        """单选语义：仅在未选中时选中，已选中则不变。"""
        if not self._checked and not self._disabled:
            self.setChecked(True)

    def setColor(self, color: Union[str, Color]) -> None:  # noqa: N802
        self._color = QColor(color)
        self.update()

    def setText(self, text: str) -> None:  # noqa: N802
        self._text = text or ""
        self.setAccessibleName(self._text.strip() if self._text.strip() else "Radio")
        self._update_geometry()
        self.update()

    def setFont(self, font: QFont) -> None:  # noqa: N802
        super().setFont(font)
        if hasattr(self, "_box_size"):
            self._update_geometry()

    def set_checked_icon(self, icon: Optional[Union[str, QIcon]]) -> None:
        self._checked_icon = self._coerce_icon(icon)
        self.update()

    def set_unchecked_icon(self, icon: Optional[Union[str, QIcon]]) -> None:
        self._unchecked_icon = self._coerce_icon(icon)
        self.update()

    def set_keep_color(self, keep: bool) -> None:
        self._keep_color = keep
        self.update()

    def set_left_label(self, left: bool) -> None:
        self._left_label = left
        self.update()

    def set_dense(self, dense: bool) -> None:
        self._dense = dense
        font = self.font()
        font.setPixelSize(14 if dense else 16)
        self.setFont(font)
        self._update_geometry()
        self.update()

    def set_group(self, group: Optional[_RadioGroup]) -> None:
        """切换互斥组；传 None 则自建一个独立组。"""
        if self._group is not None:
            self._group.remove(self)
        if group is None:
            group = _RadioGroup()
            self._group_self_owned = True
        else:
            self._group_self_owned = False
        self._group = group
        self._group.add(self)
        if self._checked:
            self._group.sync(self)

    def setDisabled(self, disabled: bool) -> None:  # noqa: N802
        self.setEnabled(not disabled)

    def setEnabled(self, enabled: bool) -> None:  # noqa: N802
        super().setEnabled(enabled)
        if hasattr(self, "_disabled"):
            self._disabled = not enabled
            if not enabled:
                self._hovered = False
            self.setCursor(
                Qt.CursorShape.PointingHandCursor if enabled else Qt.CursorShape.ArrowCursor
            )
            self.update()

    # ── 事件 ──
    def enterEvent(self, event) -> None:  # noqa: N802
        if not self._disabled and not self._hovered:
            self._hovered = True
            self.update()
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:  # noqa: N802
        if self._hovered:
            self._hovered = False
            self.update()
        super().leaveEvent(event)

    def mousePressEvent(self, event) -> None:  # noqa: N802
        if event.button() == Qt.MouseButton.LeftButton and not self._disabled:
            self._show_focus_ring = False
            self.toggle()
        super().mousePressEvent(event)

    def keyPressEvent(self, event) -> None:  # noqa: N802
        if (event.key() in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter)
                and not self._disabled):
            self.toggle()
        super().keyPressEvent(event)

    def focusInEvent(self, event) -> None:  # noqa: N802
        self._show_focus_ring = (event.reason() == Qt.FocusReason.TabFocusReason)
        self.update()
        super().focusInEvent(event)

    def focusOutEvent(self, event) -> None:  # noqa: N802
        self._show_focus_ring = False
        self.update()
        super().focusOutEvent(event)

    def _on_theme_changed(self, mode: ThemeMode) -> None:
        try:
            super()._on_theme_changed(mode)
        except AttributeError:
            pass
        self.update()

    # ── 布局 ──
    def _update_geometry(self) -> None:
        fm = QFontMetrics(self.font())
        text_width = fm.horizontalAdvance(self._text) if self._text else 0
        gap = self._gap if self._text else 0
        edge = self._edge

        total_width = edge * 2 + self._box_size + gap + text_width
        height = self._box_size + edge * 2
        self.setFixedSize(total_width, height)

    @staticmethod
    def _resolve_size(size: Union[int, str, RadioSize]) -> int:
        if isinstance(size, RadioSize):
            return size.value
        if isinstance(size, int):
            return max(12, min(40, size))
        if isinstance(size, str):
            return _SIZE_MAP.get(size.strip().lower(), RadioSize.MD.value)
        return RadioSize.MD.value

    @staticmethod
    def _coerce_icon(icon: Optional[Union[str, QIcon]]) -> Optional[QIcon]:
        if isinstance(icon, str):
            return QIcon(icon)
        return icon

    # ── 绘制 ──
    def paintEvent(self, event) -> None:  # noqa: N802
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)

        edge = self._edge
        gap = self._gap

        # 1. 圆形外框矩形
        if not self._left_label:
            box_x = float(edge)
        else:
            box_x = float(self.width() - self._box_size - edge)

        box_y = (self.height() - self._box_size) / 2.0
        box_rect = QRectF(box_x, box_y, self._box_size, self._box_size)
        ring_rect = box_rect.adjusted(1.0, 1.0, -1.0, -1.0)

        # 2. 颜色
        active_color = QColor(self._color) if not self._disabled \
            else QColor(self._color).darker(150)
        border_color = QColor(theme_manager.get_color("text_secondary"))
        border_width: float = 2.0

        if (self._hovered and not self._disabled
                and not self._checked and self._progress <= 0.0):
            border_color = QColor(self._color)

        if self._keep_color:
            border_color = QColor(active_color)
        if self._disabled:
            border_color.setAlpha(120)
            active_color.setAlpha(120)

        # 3. 外环：未选中态画描边，选中态渐变为实心
        progress = self._progress

        if progress <= 0.0:
            pen = QPen(border_color)
            pen.setWidthF(border_width)
            painter.setPen(pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawEllipse(ring_rect)

            if self._unchecked_icon and not self._unchecked_icon.isNull():
                self._draw_icon(painter, box_rect, self._unchecked_icon, opacity=1.0)
        else:
            # 阶段一：外环 → 实心填充（0.0~0.5）
            fill_t = max(0.0, min(1.0, progress / 0.5))
            fill_color = QColor(border_color)
            fill_color.setAlphaF(fill_t)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(fill_color)
            painter.drawEllipse(ring_rect)

            # 阶段一的描边淡出
            if fill_t < 1.0:
                pen = QPen(border_color)
                pen.setWidthF(border_width)
                pen.setColor(
                    QColor(
                        border_color.red(),
                        border_color.green(),
                        border_color.blue(),
                        int(border_color.alpha() * (1.0 - fill_t)),
                    )
                )
                painter.setPen(pen)
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.drawEllipse(ring_rect)

            # 阶段二：内点弹出（0.5~1.0），参考对勾的分段插值
            if progress > 0.5:
                self._draw_dot_animation(painter, ring_rect, active_color)

        # 4. 文字
        if self._text:
            text_color = QColor(theme_manager.get_color("text_primary"))
            if self._disabled:
                text_color.setAlpha(120)
            painter.setPen(text_color)
            painter.setFont(self.font())

            if self._left_label:
                text_x = float(edge)
                text_w = float(self.width() - edge * 2 - self._box_size - gap)
                align = Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
            else:
                text_x = float(edge + self._box_size + gap)
                text_w = float(self.width() - edge * 2 - self._box_size - gap)
                align = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter

            painter.drawText(
                QRectF(text_x, 0, text_w, self.height()), align, self._text
            )

        # 5. 焦点环
        self._draw_focus_ring(painter, box_rect)

    # ── 绘制辅助 ──
    def _draw_dot_animation(
            self,
            painter: QPainter,
            circle_rect: QRectF,
            active_color: QColor,
    ) -> None:
        """
        内点生长动画。

        与 Checkbox 对勾的两段插值一致：progress 的 (0.5, 1.0] 区间被映射为
        内点半径从此 0 增长到目标半径；使用圆角半径而非椭圆弧，
        因此视觉上表现为“弹出”而非“扫描”。
        """
        if self._checked_icon and not self._checked_icon.isNull():
            t = (self._progress - 0.5) / 0.5
            self._draw_icon(painter, circle_rect, self._checked_icon, opacity=t)
            return

        t = max(0.0, min(1.0, (self._progress - 0.5) / 0.5))
        if t <= 0.0:
            return

        # OutCubic 微调，让内点末段略缓，观感更接近对勾动画
        eased = 1.0 - (1.0 - t) ** 3

        dot_color = QColor(get_contrast_color(active_color.name()))
        if self._disabled:
            dot_color.setAlpha(120)

        max_radius = circle_rect.width() * 0.30
        radius = max_radius * eased
        if radius <= 0.0:
            return

        center: QPointF = circle_rect.center()
        painter.save()
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(dot_color)
        painter.drawEllipse(center, radius, radius)
        painter.restore()

    def _draw_icon(
            self,
            painter: QPainter,
            box_rect: QRectF,
            icon: QIcon,
            opacity: float,
    ) -> None:
        icon_size = box_rect.width() * 0.7
        dpr = self.devicePixelRatioF()
        phys = max(1, int(round(icon_size * dpr)))
        pix = icon.pixmap(QSize(phys, phys))
        if pix.isNull():
            return
        if pix.devicePixelRatio() != dpr:
            pix.setDevicePixelRatio(dpr)
        painter.save()
        painter.setOpacity(max(0.0, min(1.0, opacity)))
        painter.drawPixmap(
            QRectF(
                box_rect.center().x() - icon_size / 2,
                box_rect.center().y() - icon_size / 2,
                icon_size,
                icon_size,
            ),
            pix,
            QRectF(pix.rect()),
        )
        painter.restore()

    def _draw_focus_ring(self, painter: QPainter, box_rect: QRectF) -> None:
        if not (self._show_focus_ring and self.hasFocus() and not self._disabled):
            return

        color = QColor(self._color)
        if color.lightnessF() > 0.7 and not theme_manager.is_dark():
            color = QColor(theme_manager.get_color("text_primary"))
        color.setAlpha(160)

        pen = QPen(color)
        pen.setWidthF(self._FOCUS_RING_WIDTH)
        pen.setStyle(Qt.PenStyle.SolidLine)

        painter.save()
        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        inset = self._FOCUS_RING_OFFSET
        focus_rect = box_rect.adjusted(-inset, -inset, inset, inset)
        painter.drawEllipse(focus_rect)
        painter.restore()


# export-ignore
__all__ = ["Radio", "RadioSize"]
