# src/pyside_quasar/core/i18n/translator.py
"""i18n 翻译器：真实字典翻译 + locale 切换（对标 Quasar Lang 插件）。"""
from __future__ import annotations

from PySide6.QtCore import QObject, Signal


class Translator(QObject):
    """轻量翻译器：load / tr / locale，langChanged 信号真实可用。"""

    langChanged = Signal(str)  # noqa: N815

    def __init__(self, parent=None, locale: str = "zh-CN"):
        super().__init__(parent)
        self._locale = locale
        self._catalog: dict[str, dict[str, str]] = {}

    @property
    def locale(self) -> str:
        return self._locale

    def set_locale(self, locale: str) -> None:
        if locale != self._locale:
            self._locale = locale
            self.langChanged.emit(locale)

    def load(self, locale: str, entries: dict[str, str]) -> None:
        self._catalog.setdefault(locale, {}).update(entries)

    def tr(self, key: str) -> str:  # noqa: N802
        return self._catalog.get(self._locale, {}).get(key, key)


translator = Translator()

__all__ = ["Translator", "translator"]
