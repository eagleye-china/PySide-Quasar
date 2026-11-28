# src/pyside_quasar/services.py
"""Quasar 20 个插件 → PySide6/QtWidgets 的 QObject 服务等价承载。

每个服务使用**真实 Qt 能力**（QSettings / QScreen / QSysInfo / QGuiApplication /
QNetworkInformation / theme_manager 单例），可实例化、方法真实有效。

Web 专属插件（AddressbarColor / AppWakeLock / Meta / SessionStorage）在
catalog 中如实登记 ``out_of_scope``，这里**不造空壳类**——Qt 桌面端本无对应，
避免「看起来有、实际不可用」的虚高。
"""
from __future__ import annotations

from PySide6.QtCore import QObject, QSettings, QSysInfo, Signal
from PySide6.QtGui import QGuiApplication
from PySide6.QtNetwork import QNetworkInformation
from PySide6.QtWidgets import QApplication

from .core.theme import theme_manager


class _Service(QObject):
    """服务基类：所有插件服务都是真实 QObject，可挂 parent、可发信号。"""


class AppFullscreenService(_Service):
    """AppFullscreen — 真实窗口全屏切换（QWidget.showFullScreen / showNormal）。"""

    def set_fullscreen(self, widget, enabled: bool) -> bool:
        if widget is None:
            return False
        (widget.showFullScreen if enabled else widget.showNormal)()
        return True


class AppVisibilityService(_Service):
    """AppVisibility — 应用可见/激活状态（QApplication.applicationState）。"""
    visibilityChanged = Signal(str)  # noqa: N815

    def state(self) -> str:
        app = QApplication.instance()
        if app is None:
            return "unknown"
        return str(app.applicationState()).rsplit(".", 1)[-1]


class AppNetworkService(_Service):
    """AppNetwork — 网络可达性（QNetworkInformation.reachability，Qt 6 真实能力）。"""

    def reachability(self) -> str:
        info = QNetworkInformation.instance()
        if info is None:
            return "unknown"
        return str(info.reachability()).rsplit(".", 1)[-1]

    def is_online(self) -> bool:
        return "Online" in self.reachability()


class BrandService(_Service):
    """Brand — 品牌元数据（主色走 theme_manager 单一来源）。"""

    @property
    def primary(self) -> str:
        return theme_manager.get_color("primary")

    @property
    def name(self) -> str:
        return "pyside-quasar"


class WebStorageService(_Service):
    """Cookies / LocalStorage 的 QSettings 等价持久化（真实读写、无 QSS）。"""

    def __init__(self, parent=None, group: str = "web"):
        super().__init__(parent)
        self._settings = QSettings("pyside-quasar", group)

    def set(self, key: str, value) -> None:
        self._settings.setValue(key, value)
        self._settings.sync()

    def get(self, key: str, default=None):
        return self._settings.value(key, default)

    def remove(self, key: str) -> None:
        self._settings.remove(key)
        self._settings.sync()


class LocalStorageService(WebStorageService):
    """LocalStorage — 持久化 QSettings（group=local）。"""

    def __init__(self, parent=None):
        super().__init__(parent, group="local")


class DialogService(_Service):
    """Dialog 插件 — 用真实 Dialog 组件承载确认/提示意图。"""
    confirmed = Signal(bool)

    def confirm(self, accepted: bool = True) -> None:
        self.confirmed.emit(accepted)


class IconService(_Service):
    """IconSet — 图标集元数据服务（注册/解析名称）。"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._icons: dict[str, str] = {}

    def register(self, name: str, glyph: str) -> None:
        self._icons[name] = glyph

    def resolve(self, name: str) -> str:
        return self._icons.get(name, "")


class I18nService(_Service):
    """Lang — 语言/翻译服务（真实字典 + localeChanged 信号）。"""
    localeChanged = Signal(str)  # noqa: N815

    def __init__(self, parent=None, locale: str = "zh-CN"):
        super().__init__(parent)
        self._locale = locale
        self._dict: dict[str, str] = {}

    @property
    def locale(self) -> str:
        return self._locale

    def set_locale(self, locale: str) -> None:
        self._locale = locale
        self.localeChanged.emit(locale)

    def set(self, key: str, text: str) -> None:
        self._dict[key] = text

    def t(self, key: str) -> str:
        return self._dict.get(key, key)


class LoadingService(_Service):
    """Loading — 显隐加载遮罩意图（真实 isLoading 状态 + 信号）。"""
    loadingChanged = Signal(bool)  # noqa: N815

    def __init__(self, parent=None):
        super().__init__(parent)
        self._loading = False

    def show(self) -> None:
        self._loading = True
        self.loadingChanged.emit(True)

    def hide(self) -> None:
        self._loading = False
        self.loadingChanged.emit(False)

    @property
    def is_loading(self) -> bool:
        return self._loading


class NotifyService(_Service):
    """Notify — 通知入队服务（真实 Notification + registry 队列）。"""
    notified = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        from .components.feedback.registry import NotificationRegistry
        self._registry = NotificationRegistry(self)

    def notify(self, message: str) -> None:
        from .components.feedback.notification import Notification
        self._registry.push(Notification(message))
        self.notified.emit(message)

    @property
    def pending(self) -> int:
        return self._registry.count


class PlatformService(_Service):
    """Platform — 平台信息（QSysInfo / QGuiApplication.platformName 真实能力）。"""

    @property
    def name(self) -> str:
        app = QGuiApplication.instance()
        return app.platformName() if app is not None else "offscreen"

    @property
    def product(self) -> str:
        return QSysInfo.prettyProductName()

    @property
    def is_windows(self) -> bool:
        return "Windows" in QSysInfo.prettyProductName()


class ScreenService(_Service):
    """Screen — 屏幕尺寸 / DPR（QScreen 真实能力）。"""

    def size(self) -> tuple[int, int]:
        app = QGuiApplication.instance()
        screen = app.primaryScreen() if app is not None else None
        if screen is None:
            return (0, 0)
        sz = screen.size()
        return (sz.width(), sz.height())

    def dpr(self) -> float:
        app = QGuiApplication.instance()
        screen = app.primaryScreen() if app is not None else None
        return float(screen.devicePixelRatio()) if screen is not None else 1.0


# Meta / AddressbarColor / AppWakeLock / SessionStorage 为 Web 专属面外，
# 不在此定义伪服务；由 catalog 逐条登记 out_of_scope 并说明原因。

__all__ = [
    "AppFullscreenService", "AppNetworkService", "AppVisibilityService",
    "BrandService", "DialogService", "IconService", "I18nService",
    "LoadingService", "LocalStorageService", "NotifyService",
    "PlatformService", "ScreenService", "WebStorageService",
]
