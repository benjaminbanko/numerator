import sys
from PySide6.QtWidgets import QApplication
from pdf_numerator.ui import PDFNumeratorApp


def main():
    app = QApplication(sys.argv)
    window = PDFNumeratorApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()