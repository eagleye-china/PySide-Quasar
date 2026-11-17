"""主窗口：以 QML 声明式方式加载 nova_de 界面。

遵循 PySide-Nova 规范：
- UI 全部由 QML 声明式描述，Python 仅负责加载与逻辑；
- 通过 setContextProperty 暴露 Python 侧数据，
  使用 Property 做双向绑定，而不是把逻辑塞进 QML。
"""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Property, QObject, QUrl, Signal, Slot
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuick import QQuickWindow


class MainWindow(QObject):
    """QML 主窗口控制器。

    该类本身不是 QWidget，仅负责：
    1. 创建 QQmlApplicationEngine 并加载 main.qml；
    2. 向 QML 暴露可绑定的 Property；
    3. 接收来自 QML 的信号并处理业务逻辑。
    """

    # 信号名必须是 camelCase，才能作为 notify 信号被 QML 正确识别
    titleChanged: Signal = Signal()  # noqa: N815
    greetingChanged: Signal = Signal()  # noqa: N815
    quitRequested: Signal = Signal()  # noqa: N815

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._title: str = "Nova-DE"
        self._greeting: str = "Hello Nova-DE"
        self._engine: QQmlApplicationEngine | None = None
        self._root_window: QQuickWindow | None = None

    # ------------------------------------------------------------------
    # Property（供 QML 双向绑定）
    # ------------------------------------------------------------------
    def _get_title(self) -> str:
        return self._title

    def _set_title(self, value: str) -> None:
        if value == self._title:
            return
        self._title = value
        self.titleChanged.emit()

    title: Property = Property(  # type: ignore[assignment]
        str, _get_title, _set_title, notify=titleChanged
    )

    def _get_greeting(self) -> str:
        return self._greeting

    def _set_greeting(self, value: str) -> None:
        if value == self._greeting:
            return
        self._greeting = value
        self.greetingChanged.emit()

    greeting: Property = Property(  # type: ignore[assignment]
        str, _get_greeting, _set_greeting, notify=greetingChanged
    )

    # ------------------------------------------------------------------
    # 生命周期
    # ------------------------------------------------------------------
    def load(self, qml_file: Path) -> QQuickWindow:
        """创建引擎并加载 QML 文件，返回根窗口对象。"""
        engine = QQmlApplicationEngine()
        engine.rootContext().setContextProperty("backend", self)
        engine.load(QUrl.fromLocalFile(str(qml_file.resolve())))

        if not engine.rootObjects():
            raise RuntimeError(f"QML 加载失败: {qml_file}")

        root = engine.rootObjects()[0]
        if not isinstance(root, QQuickWindow):
            raise RuntimeError("QML 根对象必须是 Window")  # noqa: TRY004

        self._engine = engine
        self._root_window = root
        return root

    @Slot()
    def requestQuit(self) -> None:  # noqa: N802 - QML 侧以 requestQuit() 调用
        """QML 请求退出。"""
        self.quitRequested.emit()
        app = QGuiApplication.instance()
        if app is not None:
            app.quit()
