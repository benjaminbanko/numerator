from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton,
    QListWidget, QFileDialog, QMessageBox, QHBoxLayout
)
from pdf_paginator.services.pdf_numbering import number_pdfs


class PDFNumeratorApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF Numerator by VB")
        self.setMinimumWidth(500)

        self.layout = QVBoxLayout(self)
        self.list_widget = QListWidget()
        self.layout.addWidget(self.list_widget)

        self._init_buttons()

    def _init_buttons(self):
        buttons_layout = QHBoxLayout()

        add_btn = QPushButton("Добавить PDF")
        add_btn.clicked.connect(self.add_pdfs)
        buttons_layout.addWidget(add_btn)

        up_btn = QPushButton("↑")
        up_btn.clicked.connect(self.move_up)
        buttons_layout.addWidget(up_btn)

        down_btn = QPushButton("↓")
        down_btn.clicked.connect(self.move_down)
        buttons_layout.addWidget(down_btn)

        remove_btn = QPushButton("Удалить")
        remove_btn.clicked.connect(self.remove_selected)
        buttons_layout.addWidget(remove_btn)

        self.layout.addLayout(buttons_layout)

        process_btn = QPushButton("Пронумеровать")
        process_btn.clicked.connect(self.process_pdfs)
        self.layout.addWidget(process_btn)
