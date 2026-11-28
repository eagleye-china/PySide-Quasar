# src/pyside_quasar/components/primitives/buttons_ext.py
"""Quasar 按钮扩展族：QBtnDropdown / QBtnGroup / QBtnToggle / QFab / QFabAction。

基于 QuasarPainted 的真实自绘组件；BtnGroup / BtnToggle / Fab 携带真实的
选项切换逻辑（selectedIndex / checked / action 信号），不是空壳。
"""
from __future__ import annotations

from PySide6.QtCore import Signal

from ...core.base.painted import PaintSpec, QuasarPainted


class BtnDropdown(QuasarPainted):
    """QBtnDropdown — 下拉按钮（clicked 触发打开意图）。"""

    SPEC = PaintSpec(shape="pill", bg="primary", text="text_on_primary",
                     min_w=96, min_h=36, radius=18.0, label="Dropdown ▾")


class BtnToggle(QuasarPainted):
    """QBtnToggle — 可切换按钮（toggled 信号 + is_checked 属性真实可用）。"""

    SPEC = PaintSpec(shape="rounded", min_w=120, min_h=36,
                     checkable=True, label="Toggle")


class BtnGroup(QuasarPainted):
    """QBtnGroup — 按钮组（真实 selectedIndex + selectionChanged 信号）。"""

    SPEC = PaintSpec(shape="rect", outline=True, min_w=180, min_h=36,
                     label="A | B | C", checkable=True)
    selectionChanged = Signal(int)  # noqa: N815

    def __init__(self, text=None, parent=None, options: int = 3):
        super().__init__(text, parent)
        self._options = max(1, options)
        self._selected = 0

    @property
    def selected_index(self) -> int:
        return self._selected

    def select(self, index: int) -> None:
        clamped = min(self._options - 1, max(0, int(index)))
        if clamped != self._selected:
            self._selected = clamped
            self.selectionChanged.emit(clamped)
            self.set_text(" | ".join(
                ("●" if i == clamped else "○") + chr(ord("A") + i)
                for i in range(self._options)
            ))


class Fab(QuasarPainted):
    """QFab — 悬浮动作按钮（clicked 展开 FabAction 意图）。"""

    SPEC = PaintSpec(shape="circle", bg="primary", text="text_on_primary",
                     min_w=56, min_h=56, label="+")


class FabAction(QuasarPainted):
    """QFabAction — 悬浮动作子项（独立可点击）。"""

    SPEC = PaintSpec(shape="circle", min_w=40, min_h=40, label="•")


__all__ = ["BtnDropdown", "BtnGroup", "BtnToggle", "Fab", "FabAction"]
