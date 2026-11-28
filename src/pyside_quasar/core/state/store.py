# src/pyside_quasar/core/state/store.py
"""全局状态存储：真实 QObject 键值 store（对标 Quasar store / Vuex 等价）。"""
from __future__ import annotations

from PySide6.QtCore import QObject, Signal


class Store(QObject):
    """响应式键值 store：set/get/subscribe，stateChanged 信号真实可用。"""

    stateChanged = Signal(str, object)  # noqa: N815

    def __init__(self, parent=None, initial: dict | None = None):
        super().__init__(parent)
        self._state: dict = dict(initial or {})

    def set(self, key: str, value) -> None:
        self._state[key] = value
        self.stateChanged.emit(key, value)

    def get(self, key: str, default=None):
        return self._state.get(key, default)

    def update(self, values: dict) -> None:
        for key, value in values.items():
            self.set(key, value)

    def snapshot(self) -> dict:
        return dict(self._state)


app_store = Store()

__all__ = ["Store", "app_store"]
