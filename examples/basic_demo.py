"""nova_de 基础演示入口：启动 QML 主窗口。

运行：
    python examples/basic_demo.py
"""

from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtGui import QGuiApplication

from nova_de.ui.main_window import MainWindow


def _qml_path() -> Path:
    return Path(__file__).resolve().parent.parent / "src" / "nova_de" / "ui" / "main.qml"


def main() -> int:
    app: QGuiApplication = QGuiApplication(sys.argv)
    app.setApplicationName("Nova-DE")
    app.setOrganizationName("nova_de")

    backend = MainWindow()
    window = backend.load(_qml_path())
    window.show()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
