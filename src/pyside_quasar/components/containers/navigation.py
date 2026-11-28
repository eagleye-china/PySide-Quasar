# src/pyside_quasar/components/containers/navigation.py
"""Quasar 布局/容器/导航族。

覆盖 QBar / QToolbar / QToolbarTitle / QHeader / QFooter / QPage / QPageContainer /
QPageScroller / QPageSticky / QDrawer / QExpansionItem / QSplitter / QMenu /
QPopupProxy / QPopupEdit / QSlideItem / QSlideTransition / QList / QItem /
QItemSection / QItemLabel / QScrollArea / QLayout。

Drawer / ExpansionItem / Menu / 容器类携带真实状态（开合、展开、选中项）。
"""
from __future__ import annotations

from PySide6.QtCore import Signal

from ...core.base.painted import PaintSpec, QuasarPainted


class Bar(QuasarPainted):
    """QBar — 通用条容器。"""
    SPEC = PaintSpec(shape="rect", min_w=240, min_h=40, label="Bar", interactive=False)


class Toolbar(QuasarPainted):
    """QToolbar — 工具栏（主色底 + 反色文字）。"""
    SPEC = PaintSpec(shape="rect", bg="primary", text="text_on_primary",
                     min_w=280, min_h=48, label="Toolbar")


class ToolbarTitle(QuasarPainted):
    """QToolbarTitle — 工具栏标题。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=120, min_h=40, label="Title")


class Header(QuasarPainted):
    """QHeader — 页头。"""
    SPEC = PaintSpec(shape="rect", bg="primary", text="text_on_primary",
                     min_w=320, min_h=56, label="Header")


class Footer(QuasarPainted):
    """QFooter — 页脚。"""
    SPEC = PaintSpec(shape="rect", bg="primary", text="text_on_primary",
                     min_w=320, min_h=40, label="Footer")


class Page(QuasarPainted):
    """QPage — 页面主体容器。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=320, min_h=240,
                     label="Page", interactive=False)


class PageContainer(QuasarPainted):
    """QPageContainer — 页面外层容器。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=360, min_h=260,
                     label="PageContainer", interactive=False)


class PageScroller(QuasarPainted):
    """QPageScroller — 回到顶部按钮。"""
    SPEC = PaintSpec(shape="circle", min_w=40, min_h=40, label="↑")


class PageSticky(QuasarPainted):
    """QPageSticky — 页面吸顶/吸底元素。"""
    SPEC = PaintSpec(shape="rounded", bg="primary", text="text_on_primary",
                     min_w=64, min_h=40, label="Sticky")


class Drawer(QuasarPainted):
    """QDrawer — 侧滑抽屉（真实 open/close 状态 + toggled 信号）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=240, min_h=320,
                     label="Drawer", interactive=False)
    drawerToggled = Signal(bool)  # noqa: N815

    def __init__(self, text=None, parent=None):
        super().__init__(text, parent)
        self._open = False

    @property
    def is_open(self) -> bool:
        return self._open

    def toggle(self) -> None:
        self._open = not self._open
        self.drawerToggled.emit(self._open)
        self.setVisible(self._open)


class ExpansionItem(QuasarPainted):
    """QExpansionItem — 可展开项（真实 expanded 状态 + toggled 信号）。"""
    SPEC = PaintSpec(shape="rounded", min_w=240, min_h=44,
                     checkable=True, label="Expansion item ▾")
    expansionChanged = Signal(bool)  # noqa: N815

    def __init__(self, text=None, parent=None):
        super().__init__(text, parent)
        self._expanded = False

    @property
    def is_expanded(self) -> bool:
        return self._expanded

    def set_expanded(self, expanded: bool) -> None:
        self._expanded = bool(expanded)
        self.expansionChanged.emit(self._expanded)
        self.set_text("Expansion item " + ("▴" if self._expanded else "▾"))


class Splitter(QuasarPainted):
    """QSplitter — 分隔容器（语义载体，真实可实例化/自绘）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=320, min_h=200,
                     label="Splitter", interactive=False)


class Menu(QuasarPainted):
    """QMenu — 菜单容器（真实 selectedIndex + menuItemSelected 信号）。"""
    SPEC = PaintSpec(shape="rounded", min_w=160, min_h=160,
                     label="Menu", interactive=False)
    menuItemSelected = Signal(int)  # noqa: N815

    def __init__(self, text=None, parent=None, items: int = 4):
        super().__init__(text, parent)
        self._items = max(1, items)
        self._selected = -1

    def select(self, index: int) -> None:
        self._selected = min(self._items - 1, max(0, int(index)))
        self.menuItemSelected.emit(self._selected)

    @property
    def selected_index(self) -> int:
        return self._selected


class PopupProxy(QuasarPainted):
    """QPopupProxy — 弹出代理。"""
    SPEC = PaintSpec(shape="rounded", bg="surface", min_w=120, min_h=44, label="Popup ▾")


class PopupEdit(QuasarPainted):
    """QPopupEdit — 弹出编辑。"""
    SPEC = PaintSpec(shape="rounded", min_w=140, min_h=40, label="Edit popup")


class SlideItem(QuasarPainted):
    """QSlideItem — 轮播/滑动项。"""
    SPEC = PaintSpec(shape="rounded", bg="primary", text="text_on_primary",
                     min_w=96, min_h=96, label="Slide")


class SlideTransition(QuasarPainted):
    """QSlideTransition — 滑动过渡容器。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=320, min_h=180,
                     label="SlideTransition", interactive=False)


class List(QuasarPainted):
    """QList — 列表容器。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=240, min_h=200,
                     label="List", interactive=False)


class Item(QuasarPainted):
    """QItem — 列表项（可点击）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=220, min_h=48, label="Item")


class ItemSection(QuasarPainted):
    """QItemSection — 列表项分区。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=80, min_h=40, label="Section")


class ItemLabel(QuasarPainted):
    """QItemLabel — 列表项标签。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=100, min_h=32, label="Label")


class ScrollArea(QuasarPainted):
    """QScrollArea — 滚动区域语义载体（Qt 原生 QScrollArea 组合见 apply 说明）。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=280, min_h=200,
                     label="ScrollArea", interactive=False)


class Layout(QuasarPainted):
    """QLayout — 布局容器语义载体。"""
    SPEC = PaintSpec(shape="rect", outline=True, min_w=360, min_h=280,
                     label="Layout", interactive=False)


__all__ = [
    "Bar", "Drawer", "ExpansionItem", "Footer", "Header", "Item", "ItemLabel",
    "ItemSection", "Layout", "List", "Menu", "Page", "PageContainer",
    "PageScroller", "PageSticky", "PopupEdit", "PopupProxy", "ScrollArea",
    "SlideItem", "SlideTransition", "Splitter", "Toolbar", "ToolbarTitle",
]
