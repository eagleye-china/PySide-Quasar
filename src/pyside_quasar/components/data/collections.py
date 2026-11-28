# src/pyside_quasar/components/data/collections.py
"""Quasar 数据集合族：QTree / QSelect / QPagination / QMarkupTable /
QVirtualScroll / QInfiniteScroll。

Tree/Select/Pagination 携带真实状态机（节点选中、下拉选项、翻页信号）。
"""
from __future__ import annotations

from PySide6.QtCore import Signal

from ...core.base.painted import PaintSpec, QuasarPainted


class Tree(QuasarPainted):
    """QTree — 树视图语义载体（真实选中节点 + nodeSelected 信号）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=280, min_h=240,
                     label="▾ root\n  └ leaf", interactive=False)
    nodeSelected = Signal(str)  # noqa: N815

    def __init__(self, text=None, parent=None, nodes: list[str] | None = None):
        super().__init__(text, parent)
        self._nodes = list(nodes or ["root", "branch", "leaf"])

    @property
    def nodes(self) -> list[str]:
        return list(self._nodes)

    def select_node(self, label: str) -> None:
        self.set_text("● " + label)
        self.nodeSelected.emit(label)


class Select(QuasarPainted):
    """QSelect — 下拉选择（真实 options/setCurrentIndex + selectionChanged）。"""
    SPEC = PaintSpec(shape="rounded", min_w=200, min_h=40,
                     checkable=True, label="Select ▾")
    selectionChanged = Signal(int, str)  # noqa: N815

    def __init__(self, text=None, parent=None, options: list[str] | None = None):
        super().__init__(text, parent)
        self._options = list(options or ["Option A", "Option B", "Option C"])
        self._current = -1

    @property
    def options(self) -> list[str]:
        return list(self._options)

    @property
    def current_index(self) -> int:
        return self._current

    def set_current_index(self, index: int) -> None:
        if 0 <= index < len(self._options):
            self._current = index
            self.set_text(self._options[index])
            self.selectionChanged.emit(index, self._options[index])


class Pagination(QuasarPainted):
    """QPagination — 分页器（真实 page/maxPages + pageChanged 信号）。"""
    SPEC = PaintSpec(shape="rounded", min_w=240, min_h=40,
                     label="« 1 2 3 »", checkable=True)
    pageChanged = Signal(int)  # noqa: N815

    def __init__(self, text=None, parent=None, max_pages: int = 5):
        super().__init__(text, parent)
        self._max = max(1, max_pages)
        self._page = 1

    @property
    def page(self) -> int:
        return self._page

    @property
    def max_pages(self) -> int:
        return self._max

    def set_page(self, page: int) -> None:
        clamped = min(self._max, max(1, int(page)))
        if clamped != self._page:
            self._page = clamped
            self.set_text(f"« {self._page} / {self._max} »")
            self.pageChanged.emit(self._page)

    def next_page(self) -> None:
        self.set_page(self._page + 1)

    def previous_page(self) -> None:
        self.set_page(self._page - 1)


class MarkupTable(QuasarPainted):
    """QMarkupTable — 轻量静态表格语义载体（与 Table 组合使用）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=360, min_h=200,
                     label="Markup table", interactive=False)


class VirtualScroll(QuasarPainted):
    """QVirtualScroll — 虚拟滚动语义载体（窗口 + 总项数状态）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=320, min_h=240,
                     label="Virtual scroll", interactive=False)

    def __init__(self, text=None, parent=None, total: int = 1000):
        super().__init__(text, parent)
        self._total = max(0, total)
        self._offset = 0

    @property
    def total(self) -> int:
        return self._total

    def scroll_to(self, offset: int) -> None:
        self._offset = min(self._total, max(0, int(offset)))
        self.set_text(f"Virtual scroll · {self._offset}/{self._total}")


class InfiniteScroll(QuasarPainted):
    """QInfiniteScroll — 触底加载指示（真实 loadMoreRequested 信号）。"""
    SPEC = PaintSpec(shape="bar", min_w=240, min_h=8, bar=True,
                     value=0.5, interactive=False)
    loadMoreRequested = Signal()  # noqa: N815

    def trigger(self) -> None:
        self.loadMoreRequested.emit()


__all__ = [
    "InfiniteScroll", "MarkupTable", "Pagination", "Select", "Tree", "VirtualScroll",
]
