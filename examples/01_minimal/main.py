import sys
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

NOVA_QML_DIR = Path(__file__).resolve().parents[2] / "src" / "pyside_nova" / "qml"


def main() -> int:
    app = QGuiApplication(sys.argv)
    app.setApplicationName("PySide-Nova Minimal")

    engine = QQmlApplicationEngine()
    engine.addImportPath(str(NOVA_QML_DIR))
    engine.load(QUrl.fromLocalFile(str(Path(__file__).with_name("main.qml"))))

    if not engine.rootObjects():
        return -1
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
