import sys

from PySide6.QtWidgets import QApplication
from ui.window import NXKWindow


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("NXK Keyboard Software")

    window = NXKWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()