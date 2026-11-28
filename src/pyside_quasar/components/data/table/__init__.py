# src/pyside_quasar/components/data/table/__init__.py
"""QTable 子包：真实表格视图 / 模型 / 委托。"""
from .delegate import TableDelegate
from .model import TableModel
from .view import Table

__all__ = ["Table", "TableDelegate", "TableModel"]
