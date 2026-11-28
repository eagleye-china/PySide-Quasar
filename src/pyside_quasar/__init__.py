# src/pyside_quasar/__init__.py
"""pyside-quasar 1.0.0 — Quasar 全生态的 PySide6 / QtWidgets 实现。

Material Design · 纯 QPainter 自绘 · Zero QSS · 全局主题 · 高 DPI。

分层（详见 parity/catalog_rules.json 与 docs/CATALOG.md）
--------------------------------------------------------
- L0 核心：theme / base / router / state / events / i18n / utils / validation
- L1 基础：primitives（显示 / 输入 / 按钮族）
- L2 容器：containers（布局 / 导航 / 序列 / 步进）
- L3 数据：data（表格 / 树 / 选择 / 分页 / 虚拟滚动）
- L4 反馈：feedback（通知 / 加载 / 弹出）
- L5 指令：directives（Qt 事件过滤器等价承载）
- L6 服务：services（QSettings / QScreen / QSysInfo 等真实 Qt 能力）
- 布局壳：layouts · 业务模板：templates

全生态对标口径
--------------
以 Quasar 2.35.5 官方 dist/api 156 条（123 组件 + 13 指令 + 20 插件）为唯一上游
法源，逐条判定 disposition：适用域内全部建成**真实可实例化、可绘制、走 theme
token** 的 QtWidgets 类 / QObject 服务；Web/Vue 专属条目如实登记面外，不造空壳。
逐条台账 = parity/quasar_catalog.json（生成器派生、禁手改），视图 = docs/CATALOG.md。

Quick Start
-----------
    >>> from pyside_quasar import Button, Card, Table, theme_manager
    >>> btn = Button("Click me")
    >>> table = Table(rows=[["A", "1"], ["B", "2"]], headers=["Name", "Value"])

Homepage: https://github.com/eagleye-china/pyside-quasar
License:  MIT
"""
from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

# ── L2 容器 / 导航 / 序列 ──
from .components.containers import (
    Bar,
    Card,
    CardActions,
    CardMedia,
    CardSection,
    Carousel,
    CarouselControl,
    CarouselSlide,
    Dialog,
    DialogPosition,
    Drawer,
    ExpansionItem,
    Footer,
    Header,
    Item,
    ItemLabel,
    ItemSection,
    Layout,
    List,
    Menu,
    Page,
    PageContainer,
    PageScroller,
    PageSticky,
    PopupEdit,
    PopupProxy,
    ScrollArea,
    SlideItem,
    SlideTransition,
    Splitter,
    Step,
    Stepper,
    StepperNavigation,
    TabItem,
    TabPanel,
    TabPanels,
    Tabs,
    TabsAlign,
    TabsIndicatorPosition,
    Timeline,
    TimelineEntry,
    Toolbar,
    ToolbarTitle,
)

# ── L3 数据 ──
from .components.data import (
    InfiniteScroll,
    MarkupTable,
    Pagination,
    Select,
    Table,
    TableDelegate,
    TableModel,
    Tree,
    VirtualScroll,
)

# ── L4 反馈 ──
from .components.feedback import (
    AjaxBar,
    BottomSheet,
    InnerLoading,
    Notification,
    NotificationRegistry,
    NotifyPosition,
    NotifyType,
    Toast,
    ToastPosition,
    ToastType,
    Tooltip,
    TooltipPosition,
    TooltipTransition,
)

# ── L1 基础组件 ──
from .components.primitives import (
    Avatar,
    AvatarGroup,
    AvatarShape,
    AvatarSize,
    Badge,
    BadgeAlign,
    Banner,
    Breadcrumbs,
    BreadcrumbsEl,
    BtnDropdown,
    BtnGroup,
    BtnToggle,
    Button,
    ButtonPaintState,
    ButtonShape,
    ButtonSize,
    ButtonVariant,
    ChatMessage,
    Checkbox,
    CheckboxSize,
    CheckboxState,
    Chip,
    CircleProgress,
    ColorPicker,
    DatePicker,
    Editor,
    Fab,
    FabAction,
    Field,
    FileInput,
    Form,
    Icon,
    Image,
    Input,
    Knob,
    LineProgress,
    OptionGroup,
    Radio,
    RadioSize,
    Range,
    Rating,
    Separator,
    Skeleton,
    Slider,
    Space,
    Spinner,
    SpinnerType,
    Switch,
    TimePicker,
    Toggle,
    Uploader,
    UploaderAddTrigger,
    Video,
)

# ── L0 核心基建 ──
from .core.base import (
    PaintSpec,
    QBaseWidget,
    QuasarPainted,
    QuasarWidgetMixin,
    token_color,
)
from .core.events import EventBus, event_bus
from .core.i18n import Translator, translator
from .core.router import RouteGuard, Router, RouteTransition, TransitionType
from .core.state import AppSlice, Store, UserSlice, app_store
from .core.theme import Color, ThemeManager, ThemeMode, Token, theme_manager
from .core.utils import (
    centered,
    get_dpr,
    inset,
    make_animation,
    pill_path,
    rounded_path,
    with_alpha,
)
from .core.validation import FormValidator, ValidationRule, Validator

# ── L5 指令（Qt 事件过滤器等价承载）──
from .directives import (
    ClosePopupDirective,
    DropZoneDirective,
    IntersectionDirective,
    MorphDirective,
    MutationDirective,
    ResizeDirective,
    RippleDirective,
    ScrollDirective,
    ScrollFireDirective,
    TouchHoldDirective,
    TouchPanDirective,
    TouchRepeatDirective,
    TouchSwipeDirective,
)

# ── 布局壳 / 业务模板 ──
from .layouts import AuthCard, AuthLayout, BlankLayout, MainLayout, QuasarLayout

# ── L6 插件 / 服务 ──
from .services import (
    AppFullscreenService,
    AppNetworkService,
    AppVisibilityService,
    BrandService,
    DialogService,
    I18nService,
    IconService,
    LoadingService,
    LocalStorageService,
    NotifyService,
    PlatformService,
    ScreenService,
    WebStorageService,
)
from .templates import DashboardPage, LoginPage, QuasarPage, SettingsPage

# 元信息：pyproject 为唯一版本源，开发模式兜底与现行版本一致。
try:
    __version__: str = version("pyside-quasar")
except PackageNotFoundError:
    __version__ = "1.0.0"

try:
    __version_info__: tuple[int, ...] = tuple(
        int(x) for x in __version__.split("-")[0].split(".") if x.isdigit()
    )
except (ValueError, IndexError):
    __version_info__ = (0, 0, 0)

__author__ = "eagleye-china"
__license__ = "MIT"
__copyright__ = "Copyright (c) 2026 pyside-quasar"
__url__ = "https://github.com/eagleye-china/pyside-quasar"

__all__ = [
    "__version__", "__version_info__", "__author__", "__license__", "__url__",
    # L0 核心基建
    "theme_manager", "ThemeManager", "ThemeMode", "Color", "Token",
    "QBaseWidget", "QuasarWidgetMixin", "QuasarPainted", "PaintSpec", "token_color",
    "Router", "RouteGuard", "RouteTransition", "TransitionType",
    "Store", "app_store", "AppSlice", "UserSlice",
    "EventBus", "event_bus", "Translator", "translator",
    "FormValidator", "ValidationRule", "Validator",
    "get_dpr", "with_alpha", "rounded_path", "pill_path", "centered",
    "inset", "make_animation",
    # L1 基础组件
    "Avatar", "AvatarGroup", "AvatarShape", "AvatarSize", "Badge", "BadgeAlign",
    "Button", "ButtonVariant", "ButtonSize", "ButtonShape", "ButtonPaintState",
    "Input", "Checkbox", "CheckboxSize", "CheckboxState", "Switch", "Toggle",
    "Radio", "RadioSize", "ChatMessage", "LineProgress", "CircleProgress",
    "Banner", "Breadcrumbs", "BreadcrumbsEl", "Icon", "Separator", "Space",
    "Skeleton", "Spinner", "SpinnerType", "Rating", "Knob", "Chip", "Slider",
    "Range", "OptionGroup", "Field", "ColorPicker", "DatePicker", "TimePicker",
    "FileInput", "Editor", "Uploader", "UploaderAddTrigger", "Video", "Image",
    "Form", "BtnDropdown", "BtnGroup", "BtnToggle", "Fab", "FabAction",
    # L2 容器 / 导航 / 序列
    "Card", "CardSection", "CardActions", "CardMedia", "Tabs", "TabItem",
    "TabsAlign", "TabsIndicatorPosition", "Dialog", "DialogPosition",
    "Bar", "Toolbar", "ToolbarTitle", "Header", "Footer", "Page",
    "PageContainer", "PageScroller", "PageSticky", "Drawer", "ExpansionItem",
    "Splitter", "Menu", "PopupProxy", "PopupEdit", "SlideItem", "SlideTransition",
    "List", "Item", "ItemSection", "ItemLabel", "ScrollArea", "Layout",
    "Stepper", "Step", "StepperNavigation", "Timeline", "TimelineEntry",
    "Carousel", "CarouselControl", "CarouselSlide", "TabPanels", "TabPanel",
    # L3 数据
    "Table", "TableModel", "TableDelegate", "MarkupTable", "Tree", "Select",
    "Pagination", "VirtualScroll", "InfiniteScroll",
    # L4 反馈
    "Toast", "ToastType", "ToastPosition", "Tooltip", "TooltipPosition",
    "TooltipTransition", "Notification", "NotificationRegistry", "NotifyPosition",
    "NotifyType", "AjaxBar", "InnerLoading", "BottomSheet",
    # L5 指令
    "ClosePopupDirective", "DropZoneDirective", "IntersectionDirective",
    "MorphDirective", "MutationDirective", "ResizeDirective", "RippleDirective",
    "ScrollDirective", "ScrollFireDirective", "TouchHoldDirective",
    "TouchPanDirective", "TouchRepeatDirective", "TouchSwipeDirective",
    # L6 服务
    "AppFullscreenService", "AppVisibilityService", "AppNetworkService",
    "BrandService", "WebStorageService", "LocalStorageService", "DialogService",
    "IconService", "I18nService", "LoadingService", "NotifyService",
    "PlatformService", "ScreenService",
    # 布局壳 / 模板
    "MainLayout", "AuthLayout", "AuthCard", "BlankLayout", "QuasarLayout",
    "LoginPage", "DashboardPage", "SettingsPage", "QuasarPage",
]


def get_available_components() -> dict[str, bool]:
    """返回公开 API 面每个名称是否可解析；全生态要求 100% 为 True。"""
    result: dict[str, bool] = {}
    for name in __all__:
        if name.startswith("__"):
            continue
        try:
            getattr(__import__(__name__, fromlist=[name]), name)
            result[name] = True
        except AttributeError:
            result[name] = False
    return result
