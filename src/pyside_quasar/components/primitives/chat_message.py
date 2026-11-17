# src/pyside_quasar/components/primitives/chat_message.py
"""
QChatMessage 聊天气泡组件。
纯 QPainter 自绘，支持左右布局、自适应换行、主题适配、高 DPI。
"""

from __future__ import annotations

from PySide6.QtCore import QRectF, QSize, Qt
from PySide6.QtGui import QColor, QFontMetrics, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QWidget
from ...core.base import QBaseWidget
from ...core.theme import theme_manager

# from ...core.theme import theme_manager
# from ...core.base import QBaseWidget
__all__ = ["ChatMessage"]


class ChatMessage(QBaseWidget):
    """企业级聊天气泡。"""

    def __init__(
            self,
            text: str = "",
            name: str = "",
            stamp: str = "",
            sent: bool = False,
            avatar_text: str = "",
            parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self._text = text
        self._name = name
        self._stamp = stamp
        self._sent = sent
        self._avatar_text = avatar_text.upper() if avatar_text else ""

        # 布局常量
        self._padding_v = 10.0
        self._padding_h = 14.0
        self._avatar_size = 32.0
        self._avatar_gap = 10.0
        self._max_bubble_width_ratio = 0.75  # 气泡最大宽度占控件宽度的比例

        # 气泡小尾巴大小
        self._tail_size = 8.0

        self.setSizePolicy(
            self.sizePolicy().horizontalPolicy(),
            self.sizePolicy().verticalPolicy(),
        )

    # ================= 尺寸计算 =================
    def _get_bubble_width(self) -> float:
        """计算气泡实际的宽度（限制最大宽度，返回合适宽度）"""
        if not self._text:
            return 0.0

        fm = QFontMetrics(self.font())
        # 计算最大可用宽度
        max_w = self.width() * self._max_bubble_width_ratio

        # 计算文字实际需要的宽度（单行情况）
        text_w = fm.horizontalAdvance(self._text) + self._padding_h * 2

        # 如果文字没超过最大宽度，直接用文字宽度；超过则用最大宽度
        return min(text_w, max_w)

    def _get_text_rect(self, bubble_w: float) -> QRectF:
        """计算文字绘制的矩形区域，并返回实际高度"""
        inner_w = bubble_w - self._padding_h * 2
        fm = QFontMetrics(self.font())

        # 计算文本多行渲染时的高度
        bounding = fm.boundingRect(
            QRectF(0, 0, inner_w, 9999).toRect(),
            Qt.TextFlag.TextWordWrap | Qt.AlignmentFlag.AlignLeft,
            self._text
        )
        return QRectF(0, 0, inner_w, bounding.height())

    def sizeHint(self) -> QSize:
        if not self._text:
            return QSize(0, 0)

        # 确保有一个初始的最大宽度限制
        temp_w = self.width() if self.width() > 100 else 400
        bubble_w = min(temp_w * self._max_bubble_width_ratio,
                       QFontMetrics(self.font()).horizontalAdvance(self._text) + self._padding_h * 2)

        text_rect = self._get_text_rect(bubble_w)

        # 气泡总高度 = 文本高度 + 上下 Padding
        bubble_h = text_rect.height() + self._padding_v * 2

        # 加上名字和时间的高度（如果有）
        meta_h = 0.0
        if self._name or self._stamp:
            meta_h = QFontMetrics(self.font()).height() + 4.0

        total_h = max(bubble_h + meta_h, self._avatar_size)

        # 总宽度 = 头像 + 间距 + 气泡
        total_w = self._avatar_size + self._avatar_gap + bubble_w

        return QSize(int(total_w), int(total_h))

    # ================= 绘制逻辑 =================
    def paintEvent(self, event) -> None:
        if not self._text:
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing, True)

        # 1. 计算基础尺寸
        bubble_w = self._get_bubble_width()
        text_rect = self._get_text_rect(bubble_w)
        bubble_h = text_rect.height() + self._padding_v * 2

        # 2. 确定颜色方案
        is_dark = theme_manager.is_dark()
        if self._sent:
            bubble_bg = QColor(theme_manager.get_color("primary"))
            text_color = QColor("#FFFFFF") if bubble_bg.lightnessF() < 0.5 else QColor("#000000")
            meta_color = QColor(theme_manager.get_color("text_secondary"))
        else:
            bubble_bg = QColor(theme_manager.get_color("surface"))
            text_color = QColor(theme_manager.get_color("text_primary"))
            meta_color = QColor(theme_manager.get_color("text_secondary"))
            if not is_dark:
                # 浅色模式下接收方的背景稍微偏灰一点，增加区分度
                bubble_bg = bubble_bg.darker(105)

        # 3. 计算坐标位置
        # 处理名字和时间的高度
        meta_h = QFontMetrics(self.font()).height() + 4.0 if (self._name or self._stamp) else 0.0

        if self._sent:
            # 右侧布局：气泡在左，头像在右
            bubble_x = self.width() - self._avatar_size - self._avatar_gap - bubble_w
            avatar_x = self.width() - self._avatar_size
        else:
            # 左侧布局：头像在左，气泡在右
            avatar_x = 0.0
            bubble_x = self._avatar_size + self._avatar_gap

        # 头像垂直居中
        avatar_y = (self.height() - self._avatar_size) / 2.0

        # 气泡垂直居中
        bubble_y = (self.height() - bubble_h - meta_h) / 2.0

        # 4. 绘制头像 (如果存在)
        if self._avatar_text:
            self._draw_avatar(painter, QRectF(avatar_x, avatar_y, self._avatar_size, self._avatar_size), bubble_bg)

        # 5. 绘制气泡和文字
        bubble_rect = QRectF(bubble_x, bubble_y + meta_h, bubble_w, bubble_h)
        self._draw_bubble(painter, bubble_rect, bubble_bg, self._sent)

        # 绘制文字
        painter.setPen(QPen(text_color))
        painter.setFont(self.font())
        painter.drawText(
            bubble_rect.adjusted(self._padding_h, self._padding_v, -self._padding_h, -self._padding_v),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter | Qt.TextFlag.TextWordWrap,
            self._text
        )

        # 6. 绘制名字和时间
        if self._name or self._stamp:
            meta_font = self.font()
            meta_font.setPixelSize(12)
            painter.setFont(meta_font)
            painter.setPen(QPen(meta_color))

            meta_text = f"{self._name}  {self._stamp}".strip()

            # 让名字和时间紧贴在气泡上方或下方
            meta_rect = QRectF(bubble_x, bubble_y, bubble_w, meta_h)
            align = (Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignBottom) if self._sent else (
                    Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignBottom)
            painter.drawText(meta_rect, align, meta_text)

    def _draw_avatar(self, painter: QPainter, rect: QRectF, color: QColor):
        """绘制圆形文字头像"""
        painter.save()
        # 头像背景色
        bg = QColor(color)
        bg.setAlpha(50)
        painter.setBrush(bg)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(rect)

        # 头像文字
        painter.setPen(QPen(color))
        font = self.font()
        font.setPixelSize(14)
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, self._avatar_text[:1])
        painter.restore()

    def _draw_bubble(self, painter: QPainter, rect: QRectF, bg_color: QColor, sent: bool):
        """绘制带小尾巴的圆角气泡"""
        path = QPainterPath()
        radius = 8.0

        if sent:
            # 右侧气泡，尾巴在右下角
            tail_x = rect.right() - 4.0
            tail_y = rect.top() + 12.0  # 尾巴稍微偏上一点

            path.moveTo(rect.left(), rect.top() + radius)
            path.arcTo(rect.left(), rect.top(), radius * 2, radius * 2, 180, -90)  # 左上角
            path.lineTo(rect.right() - radius, rect.top())
            path.arcTo(rect.right() - radius * 2, rect.top(), radius * 2, radius * 2, 90, -90)  # 右上角

            # 右侧边缘，包含小尾巴
            path.lineTo(rect.right(), tail_y + self._tail_size)
            path.lineTo(tail_x + 6.0, tail_y)  # 尾巴尖端
            path.lineTo(rect.right(), rect.bottom() - radius)

            path.arcTo(rect.right() - radius * 2, rect.bottom() - radius * 2, radius * 2, radius * 2, 0, -90)  # 右下角
            path.lineTo(rect.left() + radius, rect.bottom())
            path.arcTo(rect.left(), rect.bottom() - radius * 2, radius * 2, radius * 2, 270, -90)  # 左下角
            path.closeSubpath()
        else:
            # 左侧气泡，尾巴在左上角
            tail_x = rect.left() + 4.0
            tail_y = rect.top() + 12.0

            path.moveTo(rect.left(), tail_y + self._tail_size)
            path.lineTo(tail_x + 6.0, tail_y)  # 尾巴尖端
            path.lineTo(rect.left(), rect.top() + radius)

            path.arcTo(rect.left(), rect.top(), radius * 2, radius * 2, 180, -90)  # 左上角
            path.lineTo(rect.right() - radius, rect.top())
            path.arcTo(rect.right() - radius * 2, rect.top(), radius * 2, radius * 2, 90, -90)  # 右上角
            path.lineTo(rect.right(), rect.bottom() - radius)
            path.arcTo(rect.right() - radius * 2, rect.bottom() - radius * 2, radius * 2, radius * 2, 0, -90)  # 右下角
            path.lineTo(rect.left() + radius, rect.bottom())
            path.arcTo(rect.left(), rect.bottom() - radius * 2, radius * 2, radius * 2, 270, -90)  # 左下角
            path.closeSubpath()

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(bg_color)
        painter.drawPath(path)
