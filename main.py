import sys
import glob
import ctypes

from PySide6.QtCore import QTranslator
from PySide6.QtGui import QIcon, QFontDatabase, QFont
from PySide6.QtWidgets import QApplication

from backend.paths import resource_path

APP_NAME = "PCB Debugger"
APP_ID = "spectre944.pcbdebugger"


def setup_application(app: QApplication) -> None:
    """Шрифти, іконка, переклад — все з assets/ (працює і в exe)."""
    app.setApplicationName(APP_NAME)
    app.setOrganizationName("Spectre944")

    for font_file in glob.glob(resource_path("fonts", "GigaSans", "*.ttf")):
        QFontDatabase.addApplicationFont(font_file)
    app.setFont(QFont("Giga Sans", 10))

    app.setWindowIcon(QIcon(resource_path("icons", "svg", "custom", "PCB_icon.svg")))

    # Український переклад стандартних діалогів Qt (Так/Ні, Відкрити файл…)
    translator = QTranslator(app)
    if translator.load(resource_path("locale", "qtbase_uk.qm")):
        app.installTranslator(translator)
    else:
        print("Fail to load default translation")


def main() -> int:
    # Власна іконка на панелі задач Windows (а не іконка python.exe)
    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)

    app = QApplication(sys.argv)
    setup_application(app)

    # Імпорт після QApplication: тема/іконки потребують її
    from app.ui.main_window import MainWindow

    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
