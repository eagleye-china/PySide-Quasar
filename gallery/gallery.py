# ruff: noqa: E402
"""pyside-quasar 全生态组件画廊（catalog 驱动）。

设计口径
--------
- **唯一法源**：``parity/quasar_catalog.json``（``scripts/gen_catalog.py`` 从
  Quasar 2.35.5 官方 ``dist/api`` 156 条 + ``catalog_rules.json`` 派生，禁手改）。
  本文件**不手写 156 条清单**：分组、名称、disposition、note 全部现读台账。
- **真实展示**：适用域内每条 ``qt_class`` 都实例化为真实 QWidget / QObject，
  放进滚动网格；构造契约带参的类走显式工厂，失败如实标注，不虚高、不兜空壳。
- **主题联动**：自绘组件自己监听 ``theme_manager.themeChanged``；画廊外壳只用
  ``QPalette`` + 语义 token 上色（Zero QSS），切换主题时统一重刷。Windows 下
  复用 ``utils/window_utils.py`` 的 DWM 封装让**原生标题栏**同步明/暗，非 Windows
  安全降级。
- **封版徽标**：``resources/icons/pyside-quasar-sealed.ico``（由
  ``scripts/gen_sealed_icon.py`` 从 SVG 派生、刻 ``v1.0.0``）设为应用 / 窗口图标；
  创建窗口前预置 Windows AppUserModelID，规避任务栏图标缓存。
- **可自检**：``--smoke`` 离屏构建全部页面并 ``grab()``，逐项统计，供 CI 复用；
  ``--shot PATH`` 可导出画廊截图。

运行
----
    python gallery/gallery.py                 # 打开窗口
    python gallery/gallery.py --smoke         # 离屏自检（不进事件循环）
    python gallery/gallery.py --shot out.png  # 导出截图后退出
"""

import argparse
import contextlib
import inspect
import json
import os
import sys
from pathlib import Path

# 直跑脚本时 src/ 不在 sys.path；显式前置，优先使用工作树代码（已 pip install 亦无害）。
_ROOT = Path(__file__).resolve().parent.parent
_SRC = _ROOT / "src"
if _SRC.is_dir() and str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))
# utils/window_utils.py 是仓库内既有的 DWM 封装（不在包内），根目录入 path 后复用，零手搓。
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from PySide6.QtCore import QObject, Qt  # noqa: I001
from PySide6.QtGui import QColor, QFont, QIcon, QPalette, QPixmap  # noqa: I001
from PySide6.QtWidgets import (  # noqa: I001
    QApplication,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

import pyside_quasar as pq  # noqa: I001
from pyside_quasar import theme_manager  # noqa: I001
from utils.window_utils import enable_dark_title_bar  # noqa: I001

CATALOG_PATH = _ROOT / "parity" / "quasar_catalog.json"
PIN_PATH = _ROOT.parent / "pyside-nova" / "upstream" / "quasar-pin.json"
ICON_DIR = _ROOT / "resources" / "icons"
ICON_ICO = ICON_DIR / "pyside-quasar-sealed.ico"
ICON_SVG = ICON_DIR / "pyside-quasar-sealed.svg"
APP_USER_MODEL_ID = "pyside-quasar.gallery.1_0_0"


def load_window_icon() -> QIcon:
    """优先多尺寸 ICO（Windows 原生标题栏 / 任务栏），回退矢量 SVG；缺失则空图标不崩。"""
    if ICON_ICO.is_file():
        return QIcon(str(ICON_ICO))
    if ICON_SVG.is_file():
        return QIcon(str(ICON_SVG))
    return QIcon()


def set_app_user_model_id() -> None:
    """Windows 任务栏图标按 exe + AppUserModelID 缓存，须在创建窗口前显式设定。"""
    if sys.platform != "win32":
        return
    import ctypes

    with contextlib.suppress(AttributeError, OSError):
        fn = ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID
        fn.argtypes = [ctypes.c_wchar_p]
        fn.restype = ctypes.c_long
        fn(APP_USER_MODEL_ID)


_ROLE = {
    "Window": QPalette.ColorRole.Window,
    "WindowText": QPalette.ColorRole.WindowText,
    "Dark": QPalette.ColorRole.Dark,
    "Base": QPalette.ColorRole.Base,
    "Text": QPalette.ColorRole.Text,
    "Highlight": QPalette.ColorRole.Highlight,
    "HighlightedText": QPalette.ColorRole.HighlightedText,
    "PlaceholderText": QPalette.ColorRole.PlaceholderText,
}

# 分层 → 页面标题（layer_definitions 来自台账，此处只定展示顺序）。
_LAYERS = (
    ("L1", "L1 基础组件"),
    ("L2", "L2 容器与导航"),
    ("L3", "L3 数据展示"),
    ("L4", "L4 反馈与加载"),
)

# 库自有补充：不在 Quasar 156 条逐条映射内，单独成页并如实标注，不计入覆盖率。
_LAYOUT_TEMPLATES = (
    "MainLayout",
    "AuthLayout",
    "AuthCard",
    "BlankLayout",
    "QuasarLayout",
    "LoginPage",
    "DashboardPage",
    "SettingsPage",
    "QuasarPage",
)

# 需要构造参数的类：显式工厂，避免用 try/except 掩盖真实契约。
_WIDGET_FACTORIES = {
    "Badge": lambda: pq.Badge(QPushButton("消息"), content=3),
    "TabItem": lambda: pq.TabItem("home", label="首页"),
}
_QOBJECT_FACTORIES = {
    "Router": lambda: pq.Router(QStackedWidget()),
}

# 统一连接的交互信号（任意签名均用 *args 承接）。
_INTERACT_SIGNALS = (
    "clicked",
    "toggled",
    "valueChanged",
    "removed",
    "selectionChanged",
    "pageChanged",
    "stepChanged",
    "slideChanged",
    "panelChanged",
    "drawerToggled",
    "expansionChanged",
    "menuItemSelected",
    "loadMoreRequested",
)


def load_catalog() -> dict:
    """读取唯一法源；缺失即明确报错，不静默降级、不重列清单。"""
    if not CATALOG_PATH.is_file():
        raise SystemExit(
            f"[GALLERY] 缺 {CATALOG_PATH}\n[GALLERY] 请先运行: python scripts/gen_catalog.py"
        )
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def load_observed() -> str:
    """observed 版本只登记、不投影；跨库 pin 不可读时如实返回未加载。"""
    if not PIN_PATH.is_file():
        return "未加载（缺 pyside-nova/upstream/quasar-pin.json）"
    try:
        pin = json.loads(PIN_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return "未加载（pin 解析失败）"
    for key in ("observed", "observed_version", "latest", "latest_version"):
        value = pin.get(key)
        if isinstance(value, str) and value:
            return value
    return "未登记（pin 中无 observed 字段）"


def make_instance(name: str) -> tuple[object | None, str, str]:
    """按台账的 qt_class 构造真实实例。

    返回 ``(instance, kind, error)``；kind ∈ widget / qobject / singleton。
    失败不吞异常，error 原样带回以便卡片如实标注。
    """
    obj = getattr(pq, name, None)
    if obj is None:
        return None, "", "顶层 API 未导出"
    if not inspect.isclass(obj):
        return obj, "singleton", ""
    if issubclass(obj, QWidget):
        factory = _WIDGET_FACTORIES.get(name)
        try:
            return (factory() if factory else obj()), "widget", ""
        except Exception as exc:  # 构造契约差异需如实呈现，不做静默兜底
            return None, "widget", f"{type(exc).__name__}: {exc}"
    if issubclass(obj, QObject):
        factory = _QOBJECT_FACTORIES.get(name)
        try:
            return (factory() if factory else obj()), "qobject", ""
        except Exception as exc:
            return None, "qobject", f"{type(exc).__name__}: {exc}"
    return None, "", "非 Qt 类型（枚举 / 混入）"


class _Card(QFrame):
    """一张组件卡：Quasar 名 → Qt 承载类 → 真实实例 → 台账 note。"""

    def __init__(
        self,
        quasar: str,
        qt_class: str,
        meta: str,
        note: str,
        widget: QWidget | None = None,
        error: str = "",
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.Box)
        self.setLineWidth(1)
        self.setProperty("chrome_role", "panel")
        self.haystack = " ".join((quasar, qt_class, meta, note, error)).lower()

        box = QVBoxLayout(self)
        box.setContentsMargins(12, 10, 12, 10)
        box.setSpacing(6)

        title = QLabel(f"<b>{quasar}</b> → {qt_class or '—'}")
        title.setProperty("chrome_role", "label")
        font = QFont(title.font())
        font.setBold(True)
        title.setFont(font)
        title.setWordWrap(True)
        box.addWidget(title)

        subtitle = QLabel(meta)
        subtitle.setProperty("chrome_role", "muted")
        subtitle.setWordWrap(True)
        box.addWidget(subtitle)

        if widget is not None:
            if widget.sizeHint().height() > 200:
                widget.setMaximumHeight(190)
            holder = QHBoxLayout()
            holder.addWidget(widget, 1)
            box.addLayout(holder)
        elif error:
            warn = QLabel(f"构造失败 · {error}")
            warn.setProperty("chrome_role", "muted")
            warn.setWordWrap(True)
            box.addWidget(warn)
        else:
            info = QLabel("QObject 服务 / 指令 · 非可视承载（见页内自检）")
            info.setProperty("chrome_role", "muted")
            info.setWordWrap(True)
            box.addWidget(info)

        if note:
            desc = QLabel(note)
            desc.setProperty("chrome_role", "muted")
            desc.setWordWrap(True)
            box.addWidget(desc)


class _CardGrid(QWidget):
    """两列自适应网格，卡片随窗口宽度伸展。"""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._grid = QGridLayout(self)
        self._grid.setContentsMargins(0, 0, 0, 0)
        self._grid.setHorizontalSpacing(12)
        self._grid.setVerticalSpacing(12)
        self._grid.setColumnStretch(0, 1)
        self._grid.setColumnStretch(1, 1)
        self._row = 0
        self._col = 0

    def add(self, card: _Card) -> None:
        self._grid.addWidget(card, self._row, self._col)
        self._col += 1
        if self._col >= 2:
            self._col = 0
            self._row += 1


class _GalleryWindow(QMainWindow):
    """catalog 驱动的主窗口。"""

    def __init__(self, catalog: dict) -> None:
        super().__init__()
        self._catalog = catalog
        self._cards: list[_Card] = []
        self._connections: list[object] = []
        self._directive_instances: list[QObject] = []
        self._service_instances: list[QObject] = []
        self._detachables: list[object] = []
        self._demo_target = QWidget(self)  # 指令 attach 的真实宿主，保持强引用
        self._stats = {"ok": 0, "fail": 0, "qobject": 0}

        self.setWindowTitle(f"pyside-quasar {pq.__version__} · Quasar 全生态组件画廊")
        self.setWindowIcon(load_window_icon())
        self.resize(1240, 820)
        self.setMinimumSize(940, 620)
        self.setProperty("chrome_role", "window")

        central = QWidget(self)
        central.setProperty("chrome_role", "window")
        self.setCentralWidget(central)
        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        self._nav = QListWidget()
        self._nav.setFixedWidth(216)
        self._nav.setProperty("chrome_role", "list")
        root.addWidget(self._nav)

        right = QWidget()
        right.setProperty("chrome_role", "window")
        right_layout = QVBoxLayout(right)
        right_layout.setContentsMargins(14, 12, 14, 8)
        right_layout.setSpacing(10)
        root.addWidget(right, 1)

        toolbar = QFrame()
        toolbar.setProperty("chrome_role", "panel")
        toolbar.setFrameShape(QFrame.Shape.Box)
        toolbar.setLineWidth(1)
        bar = QHBoxLayout(toolbar)
        bar.setContentsMargins(12, 8, 12, 8)
        bar.setSpacing(10)
        heading = QLabel("Quasar 全生态 · 逐条台账驱动的组件画廊")
        heading.setProperty("chrome_role", "label")
        hfont = QFont(heading.font())
        hfont.setBold(True)
        hfont.setPointSize(hfont.pointSize() + 2)
        heading.setFont(hfont)
        bar.addWidget(heading)
        bar.addStretch(1)
        self._search = QLineEdit()
        self._search.setPlaceholderText("搜索组件 / Quasar 名 / note…")
        self._search.setFixedWidth(260)
        self._search.setProperty("chrome_role", "input")
        self._search.textChanged.connect(self._apply_filter)
        bar.addWidget(self._search)

        def toggle_theme(*_args) -> None:
            theme_manager.toggle()

        theme_btn = pq.Button("切换主题")
        theme_btn.clicked.connect(toggle_theme)
        self._connections.append(toggle_theme)
        bar.addWidget(theme_btn)
        right_layout.addWidget(toolbar)

        self._stack = QStackedWidget()
        right_layout.addWidget(self._stack, 1)

        status = self.statusBar()
        status.setProperty("chrome_role", "panel")
        self._status = status

        self._build_overview()
        self._build_layer_pages()
        self._build_directives()
        self._build_services()
        self._build_layout_templates()
        self._build_out_of_scope()

        self._nav.currentRowChanged.connect(self._on_page_changed)
        self._nav.setCurrentRow(0)
        theme_manager.themeChanged.connect(self._on_theme_changed)
        self._paint_chrome()
        self._on_page_changed(0)

    # ── 页面骨架 ────────────────────────────────────────────────────────
    def _add_page(self, label: str, description: str) -> tuple[_CardGrid, QVBoxLayout]:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        content = QWidget()
        content.setProperty("chrome_role", "window")
        scroll.setWidget(content)
        col = QVBoxLayout(content)
        col.setContentsMargins(4, 4, 12, 16)
        col.setSpacing(10)

        desc = QLabel(description)
        desc.setProperty("chrome_role", "muted")
        desc.setWordWrap(True)
        col.addWidget(desc)

        grid = _CardGrid()
        col.addWidget(grid)
        col.addStretch(1)

        self._stack.addWidget(scroll)
        self._nav.addItem(label)
        return grid, col

    def _add_card(self, grid: _CardGrid, card: _Card) -> None:
        grid.add(card)
        self._cards.append(card)

    def _register_widget(self, name: str, widget: QWidget) -> None:
        for signal_name in _INTERACT_SIGNALS:
            sig = getattr(widget, signal_name, None)
            if sig is None or not (hasattr(sig, "connect") and hasattr(sig, "emit")):
                continue

            def handler(*_args, n=name, s=signal_name) -> None:
                self._on_interact(n, s)

            sig.connect(handler)
            self._connections.append(handler)  # 保持强引用，避免 Qt 弱引用导致连接失效

    def _card_for(self, entry: dict, grid: _CardGrid, layer: str | None = None) -> None:
        name = entry.get("qt_class") or ""
        disposition = entry.get("disposition", "")
        note = entry.get("note", "") or ""
        meta = " · ".join(x for x in (layer, disposition) if x)
        instance, kind, error = make_instance(name) if name else (None, "", "无 qt_class")
        if kind == "widget" and isinstance(instance, QWidget):
            self._register_widget(name, instance)
            if hasattr(instance, "detach"):
                self._detachables.append(instance)
            self._stats["ok"] += 1
            widget, err = instance, ""
        elif kind == "qobject":
            self._stats["qobject"] += 1
            self._stats["fail"] += int(bool(error))
            widget, err = None, ""
        else:
            widget = None
            err = error or "非可视承载"
            self._stats["fail"] += int(bool(error))
        self._add_card(grid, _Card(entry["quasar"], name, meta, note, widget, err))

    # ── 各分组 ──────────────────────────────────────────────────────────
    def _build_overview(self) -> None:
        grid, col = self._add_page("概览", "法源链、真实统计与边界声明（全部现读台账，不手写清单）")
        cat = self._catalog
        totals = cat.get("totals", {})
        by_disp = totals.get("by_disposition", {})
        by_layer = totals.get("by_layer", {})
        discipline = cat.get("coverage_discipline", {})
        pinned = cat.get("pinned_version", "未登记")
        observed = load_observed()
        signature = str(cat.get("signature", ""))
        qt_classes = {e["qt_class"] for e in cat["entries"] if e.get("qt_class")}

        disp_rows = "".join(
            f"<tr><td>{k}</td><td align='right'><b>{v}</b></td></tr>"
            for k, v in sorted(by_disp.items())
        )
        layer_rows = "".join(
            f"<tr><td>{k}</td><td align='right'><b>{v}</b></td></tr>"
            for k, v in sorted(by_layer.items())
        )
        rule_rows = "".join(f"<li><b>{k}</b>：{v}</li>" for k, v in discipline.items())
        html = f"""
        <h2>pyside-quasar {pq.__version__} · Quasar 全生态对标</h2>
        <p>{cat.get("relationship", "")}</p>
        <table cellpadding='6'>
          <tr><td><b>唯一上游</b></td><td>Quasar <b>{pinned}</b> 官方 dist/api · 156 条</td></tr>
          <tr><td><b>Observed upstream</b></td><td>{observed}（只登记，不投影）</td></tr>
          <tr><td><b>上游条目</b></td><td><b>{totals.get("upstream_entries", "—")}</b></td></tr>
          <tr><td><b>适用域 / 面外 / 悬空</b></td>
              <td><b>{totals.get("in_scope", "—")} / {totals.get("out_of_scope", "—")} /
              {totals.get("unmapped", "—")}</b></td></tr>
          <tr><td><b>公开 API 名</b></td><td>{len(pq.__all__)}
              （含 {len([n for n in pq.__all__ if n.startswith("__")])} 个元信息名）</td></tr>
          <tr><td><b>台账承载类</b></td><td>{len(qt_classes)} 个去重 qt_class</td></tr>
          <tr><td><b>catalog signature</b></td><td><code>{signature[:24]}…</code></td></tr>
        </table>
        <h3>disposition 分布</h3>
        <table cellpadding='6'>{disp_rows}</table>
        <h3>layer 分布</h3>
        <table cellpadding='6'>{layer_rows}</table>
        <h3>覆盖纪律（法源原文）</h3>
        <ul>{rule_rows}</ul>
        <p>生成物：<code>parity/quasar_catalog.json</code> · 视图：<code>docs/CATALOG.md</code> ·
        生成器：<code>scripts/gen_catalog.py</code>（<code>--check</code> 幂等）。</p>
        """
        label = QLabel(html)
        label.setProperty("chrome_role", "label")
        label.setWordWrap(True)
        label.setTextFormat(Qt.TextFormat.RichText)
        col.insertWidget(1, label)
        self._add_card(
            grid,
            _Card(
                "CATALOG.md",
                "docs/CATALOG.md",
                "人读视图 · 生成物禁手改",
                "156 条逐条台账由生成器派生；本画廊分组亦现读同一份 JSON。",
            ),
        )
        self._add_card(
            grid,
            _Card(
                "GEN",
                "scripts/gen_catalog.py",
                "唯一生成器 · sha256 封印",
                "签名覆盖逐条 disposition；--check 漂移即红。",
            ),
        )

    def _build_layer_pages(self) -> None:
        entries = self._catalog["entries"]
        for layer, label in _LAYERS:
            rows = [
                e
                for e in entries
                if e.get("layer") == layer
                and e.get("disposition") in ("widget", "alias", "family")
                and e.get("qt_class")
            ]
            distinct = len({e["qt_class"] for e in rows})
            grid, _ = self._add_page(
                label,
                f"{layer} · 台账 {len(rows)} 条映射 / {distinct} 个去重 Qt 承载类，"
                "全部实例化为真实 QtWidgets 组件；点击组件可在状态栏看到交互信号。",
            )
            seen: set[str] = set()
            for entry in rows:
                name = entry["qt_class"]
                if name in seen:
                    continue  # 同一 Qt 类承载多个 Quasar 名时只展示一次，计数仍按台账条数
                seen.add(name)
                self._card_for(entry, grid, layer)

    def _build_directives(self) -> None:
        entries = [e for e in self._catalog["entries"] if e.get("disposition") == "directive"]
        grid, col = self._add_page(
            "L5 指令（Qt 事件）",
            "Vue / Quasar 指令在 QtWidgets 下的等价承载：QObject 事件过滤器，"
            "真实 installEventFilter / removeEventFilter。点击「运行自检」逐条挂载。",
        )

        def run_directives(*_args) -> None:
            self._selftest_directives()

        btn = pq.Button("运行自检 · 逐条 attach / detach")
        btn.clicked.connect(run_directives)
        self._connections.append(run_directives)
        col.insertWidget(1, btn)
        self._directive_result = QLabel("尚未运行")
        self._directive_result.setProperty("chrome_role", "muted")
        self._directive_result.setWordWrap(True)
        col.insertWidget(2, self._directive_result)
        for entry in entries:
            self._add_card(
                grid,
                _Card(
                    entry["quasar"],
                    entry.get("qt_class") or "",
                    "L5 · directive · QObject",
                    entry.get("note", "") or "",
                ),
            )

    def _build_services(self) -> None:
        entries = [e for e in self._catalog["entries"] if e.get("disposition") == "service"]
        grid, col = self._add_page(
            "L6 插件与服务",
            "Quasar 插件在桌面端的真实 Qt 能力承载（QSettings / QScreen / QSysInfo / "
            "QNetworkInformation…）。可视承载者直接展示实例，QObject 服务逐条自检。",
        )

        def run_services(*_args) -> None:
            self._selftest_services()

        btn = pq.Button("运行自检 · 逐条实例化")
        btn.clicked.connect(run_services)
        self._connections.append(run_services)
        col.insertWidget(1, btn)
        self._service_result = QLabel("尚未运行")
        self._service_result.setProperty("chrome_role", "muted")
        self._service_result.setWordWrap(True)
        col.insertWidget(2, self._service_result)
        for entry in entries:
            self._card_for(entry, grid, "L6")

    def _build_layout_templates(self) -> None:
        grid, _ = self._add_page(
            "布局壳 / 模板",
            "pyside-quasar 库自有补充（布局壳 5 + 业务模板 4），"
            "不在 Quasar 156 条逐条映射内、不计入覆盖率，如实单列。",
        )
        for name in _LAYOUT_TEMPLATES:
            instance, _kind, error = make_instance(name)
            widget = instance if isinstance(instance, QWidget) else None
            if widget is not None:
                self._register_widget(name, widget)
                if hasattr(widget, "detach"):
                    self._detachables.append(widget)
                self._stats["ok"] += 1
            else:
                self._stats["fail"] += 1
            self._add_card(
                grid,
                _Card(
                    name,
                    name,
                    "库自有补充 · 非 156 条映射",
                    "布局壳 / 业务模板页，独立成页展示。",
                    widget,
                    error,
                ),
            )

    def _build_out_of_scope(self) -> None:
        entries = [e for e in self._catalog["entries"] if e.get("disposition") == "out_of_scope"]
        grid, _ = self._add_page(
            "面外登记",
            "Web / Vue / 浏览器专属语义，桌面 QtWidgets 无对应：如实登记、"
            "不算覆盖、不造空壳（0 ≠ 已覆盖）。",
        )
        for entry in entries:
            self._add_card(
                grid,
                _Card(
                    entry["quasar"],
                    "—",
                    "out_of_scope · 面外",
                    entry.get("note", "") or "",
                ),
            )

    # ── 生命周期清理 ────────────────────────────────────────────────────
    def cleanup(self) -> None:
        """退出前解绑浮层组件的事件过滤器，避免 Qt 析构期访问已回收的 Python 属性。"""
        for obj in self._detachables:
            with contextlib.suppress(RuntimeError, AttributeError):
                obj.detach()
        self._detachables.clear()

    def closeEvent(self, event) -> None:  # noqa: N802
        self.cleanup()
        super().closeEvent(event)

    def showEvent(self, event) -> None:  # noqa: N802
        super().showEvent(event)
        self._sync_title_bar()

    def _sync_title_bar(self) -> None:
        """DARK 时同步 Windows 原生标题栏；复用 utils/window_utils.py 的 DWM 封装。

        标题栏是操作系统绘制的，QPalette 管不到；该函数内部用 QTimer 延迟 10ms
        确保 winId 有效，并做 Win10 属性 20 → 19 回退。非 Windows 直接安全返回。
        """
        enable_dark_title_bar(self, theme_manager.is_dark())

    # ── 交互 / 主题 / 过滤 ──────────────────────────────────────────────
    def _on_interact(self, name: str, signal_name: str) -> None:
        self._status.showMessage(f"{name} · {signal_name} 触发", 3000)

    def _on_theme_changed(self, *_args) -> None:
        self._paint_chrome()
        self._sync_title_bar()
        mode = "DARK" if theme_manager.is_dark() else "LIGHT"
        self._status.showMessage(f"主题已切换 → {mode}（自绘组件 + 原生标题栏同步重绘）", 4000)

    def _on_page_changed(self, row: int) -> None:
        if row < 0:
            return
        self._stack.setCurrentIndex(row)
        self._apply_filter(self._search.text())

    def _apply_filter(self, text: str) -> None:
        needle = text.strip().lower()
        matched = 0
        for card in self._cards:
            visible = not needle or needle in card.haystack
            card.setVisible(visible)
            matched += int(visible)
        suffix = f" · 匹配 {matched}/{len(self._cards)}" if needle else ""
        mode = "DARK" if theme_manager.is_dark() else "LIGHT"
        self._status.showMessage(
            f"pinned {self._catalog.get('pinned_version', '—')} · {mode} · "
            f"{len(self._cards)} 张卡片 · 实例化 OK {self._stats['ok']} / "
            f"FAIL {self._stats['fail']} · QObject {self._stats['qobject']}{suffix}"
        )

    def _paint_chrome(self) -> None:
        """外壳只用 QPalette + 语义 token 上色（不写 setStyleSheet）。"""
        tm = theme_manager
        keys = (
            "background",
            "surface",
            "border",
            "text_primary",
            "text_secondary",
            "primary",
            "text_on_primary",
        )
        colors = {k: QColor(tm.get_color(k)) for k in keys}
        for widget in self.findChildren(QWidget):
            role = widget.property("chrome_role")
            if not role:
                continue
            pal = widget.palette()
            if role == "window":
                pal.setColor(_ROLE["Window"], colors["background"])
                pal.setColor(_ROLE["WindowText"], colors["text_primary"])
                widget.setAutoFillBackground(True)
            elif role == "panel":
                pal.setColor(_ROLE["Window"], colors["surface"])
                pal.setColor(_ROLE["WindowText"], colors["text_primary"])
                pal.setColor(_ROLE["Dark"], colors["border"])
                widget.setAutoFillBackground(True)
            elif role == "list":
                pal.setColor(_ROLE["Base"], colors["surface"])
                pal.setColor(_ROLE["Text"], colors["text_primary"])
                pal.setColor(_ROLE["Highlight"], colors["primary"])
                pal.setColor(_ROLE["HighlightedText"], colors["text_on_primary"])
            elif role == "label":
                pal.setColor(_ROLE["WindowText"], colors["text_primary"])
            elif role == "muted":
                pal.setColor(_ROLE["WindowText"], colors["text_secondary"])
            elif role == "input":
                pal.setColor(_ROLE["Base"], colors["surface"])
                pal.setColor(_ROLE["Text"], colors["text_primary"])
                pal.setColor(_ROLE["PlaceholderText"], colors["text_secondary"])
            widget.setPalette(pal)

    # ── 自检 ────────────────────────────────────────────────────────────
    def _selftest_directives(self) -> None:
        names = [
            e["qt_class"]
            for e in self._catalog["entries"]
            if e.get("disposition") == "directive" and e.get("qt_class")
        ]
        self._directive_instances.clear()
        failures: list[str] = []
        for name in names:
            obj, _kind, error = make_instance(name)
            if obj is None:
                failures.append(f"{name}: {error}")
                continue
            if hasattr(obj, "attach") and hasattr(obj, "detach"):
                try:
                    obj.attach(self._demo_target)
                    obj.detach()
                except Exception as exc:
                    failures.append(f"{name}: {type(exc).__name__}")
                    continue
            self._directive_instances.append(obj)
        ok = len(names) - len(failures)
        text = f"指令自检：{ok}/{len(names)} attach / detach 通过"
        if failures:
            text += " · 失败 " + "; ".join(failures[:3])
        self._directive_result.setText(text)
        self._status.showMessage(text, 5000)

    def _selftest_services(self) -> None:
        names = [
            e["qt_class"]
            for e in self._catalog["entries"]
            if e.get("disposition") == "service" and e.get("qt_class")
        ]
        self._service_instances.clear()
        failures: list[str] = []
        for name in names:
            obj, _kind, error = make_instance(name)
            if obj is None:
                failures.append(f"{name}: {error}")
            else:
                self._service_instances.append(obj)
        ok = len(names) - len(failures)
        text = f"服务自检：{ok}/{len(names)} 真实实例化通过"
        if failures:
            text += " · 失败 " + "; ".join(failures[:3])
        self._service_result.setText(text)
        self._status.showMessage(text, 5000)

    @property
    def stats(self) -> dict:
        return {
            "catalog_entries": len(self._catalog["entries"]),
            "pages": self._stack.count(),
            "cards": len(self._cards),
            "instances_ok": self._stats["ok"],
            "instances_fail": self._stats["fail"],
            "qobjects": self._stats["qobject"],
        }


def build_gallery() -> _GalleryWindow:
    """构建并返回画廊窗口（不进入事件循环，便于离屏自检 / 测试复用）。"""
    app = QApplication.instance()
    if app is not None:
        app.setWindowIcon(load_window_icon())
    return _GalleryWindow(load_catalog())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="pyside-quasar 全生态组件画廊")
    parser.add_argument("--smoke", action="store_true", help="离屏构建 + grab，逐项统计后退出")
    parser.add_argument("--shot", type=Path, default=None, help="导出画廊截图到指定路径后退出")
    args = parser.parse_args(argv)

    headless = args.smoke or args.shot is not None
    if headless:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        # offscreen 平台默认不带系统字体，中文会渲染成方块；只在 Windows 且
        # 字体目录存在时补 QT_QPA_FONTDIR，setdefault 不覆盖用户显式设置。
        if os.name == "nt":
            font_dir = Path("C:/Windows/Fonts")
            if font_dir.is_dir():
                os.environ.setdefault("QT_QPA_FONTDIR", str(font_dir))
    set_app_user_model_id()
    app = QApplication.instance()
    if app is None:
        app = QApplication([sys.argv[0]] if headless else sys.argv)
    app.setWindowIcon(load_window_icon())

    window = build_gallery()
    if headless:
        window.resize(1240, 820)
        window.show()
        app.processEvents()
        pixmap: QPixmap = window.grab()
        if args.shot is not None:
            args.shot.parent.mkdir(parents=True, exist_ok=True)
            if not pixmap.save(str(args.shot)):
                print(f"[GALLERY] 截图保存失败: {args.shot}")
                window.cleanup()
                return 1
            print(f"[GALLERY] 截图已写入 {args.shot} ({pixmap.width()}x{pixmap.height()})")
        stats = window.stats
        print(
            f"[GALLERY] catalog {stats['catalog_entries']} 条 · 分组 {stats['pages']} · "
            f"卡片 {stats['cards']} · 实例化 OK {stats['instances_ok']} / "
            f"FAIL {stats['instances_fail']} · QObject {stats['qobjects']}"
        )
        ok = stats["instances_fail"] == 0
        print("[GALLERY] SMOKE PASS" if ok else "[GALLERY] SMOKE FAIL")
        window.cleanup()
        window.close()
        app.processEvents()
        return 0 if ok else 1

    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
