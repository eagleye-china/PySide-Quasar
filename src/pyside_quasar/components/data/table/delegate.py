# src/pyside_quasar/components/data/table/delegate.py
"""QTable 单元格委托：纯 QPainter 自绘文本，颜色走 theme token（Zero QSS）。"""
from __future__ import annotations

from PySide6.QtCore import QModelIndex, QRectF, Qt
from PySide6.QtGui import QPainter, QPen
from PySide6.QtWidgets import QStyle, QStyledItemDelegate, QStyleOptionViewItem

from ....core.base.painted import token_color


class TableDelegate(QStyledItemDelegate):
    """单元格自绘委托：选中态用强调色，文本色走语义 token。"""

    def paint(self, painter: QPainter, option: QStyleOptionViewItem,
              index: QModelIndex) -> None:  # noqa: N802
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        rect = QRectF(option.rect).adjusted(0.5, 0.5, -0.5, -0.5)
        selected = bool(option.state & QStyle.StateFlag.State_Selected)
        if selected:
            painter.fillRect(rect, token_color("primary"))
            painter.setPen(QPen(token_color("text_on_primary")))
        else:
            painter.setPen(QPen(token_color("text_primary")))
        painter.drawText(
            rect.adjusted(8, 0, -8, 0),
            Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft,
            str(index.data(Qt.ItemDataRole.DisplayRole) or ""),
        )
        border = QPen(token_color("border"))
        border.setWidthF(0.5)
        painter.setPen(border)
        painter.drawLine(rect.bottomLeft(), rect.bottomRight())
        painter.restore()


__all__ = ["TableDelegate"]
