# src/pyside_quasar/core/state/slices/user_slice.py
"""用户级状态切片：基于 Store 的命名空间快捷访问。"""
from __future__ import annotations

from ..store import Store


class UserSlice:
    """用户状态切片：name / logged_in 等键的类型化访问。"""

    def __init__(self, store: Store):
        self._store = store

    def login(self, name: str) -> None:
        self._store.update({"user.name": name, "user.logged_in": True})

    def logout(self) -> None:
        self._store.update({"user.name": "", "user.logged_in": False})

    def name(self) -> str:
        return self._store.get("user.name", "")

    def is_logged_in(self) -> bool:
        return bool(self._store.get("user.logged_in", False))


__all__ = ["UserSlice"]
