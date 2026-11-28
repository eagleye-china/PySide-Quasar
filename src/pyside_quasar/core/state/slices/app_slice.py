# src/pyside_quasar/core/state/slices/app_slice.py
"""应用级状态切片：基于 Store 的命名空间快捷访问。"""
from __future__ import annotations

from ..store import Store


class AppSlice:
    """应用状态切片：theme / busy / title 等键的类型化访问。"""

    def __init__(self, store: Store):
        self._store = store

    def set_theme(self, value: str) -> None:
        self._store.set("app.theme", value)

    def theme(self) -> str:
        return self._store.get("app.theme", "dark")

    def set_busy(self, busy: bool) -> None:
        self._store.set("app.busy", bool(busy))

    def is_busy(self) -> bool:
        return bool(self._store.get("app.busy", False))


__all__ = ["AppSlice"]
