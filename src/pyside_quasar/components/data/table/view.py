# src/pyside_quasar/components/data/table/view.py
"""QTable 视图：基于真实 QTableView + TableModel + TableDelegate 的组合。"""
from __future__ import annotations

from PySide6.QtWidgets import QTableView, QWidget

from .delegate import TableDelegate
from .model import TableModel


class Table(QTableView):
    """QTable — 真实可运行的表格视图（模型/委托/表头自适应）。

    构造参数可选 ``rows``（二维数据）与 ``headers``（列名）；二者为空时
    仍返回一个合法空表，保证任何场景可零参实例化。
    """

    def __init__(self, rows: list[list[str]] | None = None,
                 headers: list[str] | None = None, parent: QWidget | None = None):
        super().__init__(parent)
        self._model = TableModel(rows, headers, self)
        self.setModel(self._model)
        self.setItemDelegate(TableDelegate(self))
        hdr = self.horizontalHeader()
        if hdr is not None:
            hdr.setStretchLastSection(True)
        self.setAlternatingRowColors(False)

    def set_rows(self, rows: list[list[str]]) -> None:
        self._model.set_rows(rows)

    def set_headers(self, headers: list[str]) -> None:
        self._model.set_headers(headers)

    @property
    def row_count(self) -> int:
        return self._model.rowCount()


__all__ = ["Table", "TableDelegate", "TableModel"]
