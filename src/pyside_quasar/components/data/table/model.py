# src/pyside_quasar/components/data/table/model.py
"""QTable 的真实数据模型：基于 QAbstractTableModel，Zero QSS。"""
from __future__ import annotations

from PySide6.QtCore import QAbstractTableModel, QModelIndex, Qt


class TableModel(QAbstractTableModel):
    """二维表数据模型（rows = list[list[str]]，headers = list[str]）。"""

    def __init__(self, rows: list[list[str]] | None = None,
                 headers: list[str] | None = None, parent=None):
        super().__init__(parent)
        self._rows: list[list[str]] = [list(r) for r in (rows or [])]
        self._headers: list[str] = list(headers or [])

    def rowCount(self, parent=None) -> int:  # noqa: N802
        parent = QModelIndex() if parent is None else parent
        return 0 if parent.isValid() else len(self._rows)

    def columnCount(self, parent=None) -> int:  # noqa: N802
        parent = QModelIndex() if parent is None else parent
        return 0 if parent.isValid() else (
            len(self._headers) or (len(self._rows[0]) if self._rows else 0)
        )

    def data(self, index: QModelIndex, role=Qt.ItemDataRole.DisplayRole):  # noqa: N802
        if not index.isValid():
            return None
        if role in (Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole):
            row, col = index.row(), index.column()
            if 0 <= row < len(self._rows) and 0 <= col < len(self._rows[row]):
                return self._rows[row][col]
        return None

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):  # noqa: N802
        if (role == Qt.ItemDataRole.DisplayRole
                and orientation == Qt.Orientation.Horizontal
                and 0 <= section < len(self._headers)):
            return self._headers[section]
        return None

    def set_rows(self, rows: list[list[str]]) -> None:
        self.beginResetModel()
        self._rows = [list(r) for r in rows]
        self.endResetModel()

    def set_headers(self, headers: list[str]) -> None:
        self.beginResetModel()
        self._headers = list(headers)
        self.endResetModel()


__all__ = ["TableModel"]
