import sys
import os
import fitz  # PyMuPDF
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QListWidget, QFileDialog, QMessageBox, QHBoxLayout
)


class PDFPaginator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF Numerator by VB")
        self.setMinimumWidth(500)

        self.layout = QVBoxLayout(self)

        self.list_widget = QListWidget()
        self.layout.addWidget(self.list_widget)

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

    def add_pdfs(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "Выберите PDF", "", "PDF Files (*.pdf)"
        )
        for file in files:
            if file not in [self.list_widget.item(i).text() for i in range(self.list_widget.count())]:
                self.list_widget.addItem(file)

    def move_up(self):
        row = self.list_widget.currentRow()
        if row > 0:
            item = self.list_widget.takeItem(row)
            self.list_widget.insertItem(row - 1, item)
            self.list_widget.setCurrentRow(row - 1)

    def move_down(self):
        row = self.list_widget.currentRow()
        if row < self.list_widget.count() - 1:
            item = self.list_widget.takeItem(row)
            self.list_widget.insertItem(row + 1, item)
            self.list_widget.setCurrentRow(row + 1)

    def remove_selected(self):
        row = self.list_widget.currentRow()
        if row >= 0:
            self.list_widget.takeItem(row)

    def process_pdfs(self):
        if self.list_widget.count() == 0:
            QMessageBox.warning(self, "Ошибка", "Добавьте PDF файлы")
            return

        pdf_paths = [self.list_widget.item(i).text() for i in range(self.list_widget.count())]

        # считаем общее количество страниц
        total_pages = 0
        pdf_docs = []

        for path in pdf_paths:
            doc = fitz.open(path)
            pdf_docs.append(doc)
            total_pages += doc.page_count

        global_page_number = 1

        for idx, doc in enumerate(pdf_docs):
            for page_index in range(doc.page_count):
                page = doc[page_index]

                # Номер НЕ ставим только на первую страницу ВСЕГО комплекта
                if global_page_number > 1:
                    text = f"{global_page_number} / {total_pages}"

                    rect = page.rect
                    x = rect.width - 120
                    y = rect.height - 30

                    page.insert_text(
                        (x, y),
                        text,
                        fontsize=12,
                        color=(0, 0, 0)
                    )

                global_page_number += 1

            original_path = pdf_paths[idx]
            base, ext = os.path.splitext(original_path)
            output_path = base + "_numbered.pdf"
            doc.save(output_path)
            doc.close()

        QMessageBox.information(self, "Готово", "Нумерация завершена")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PDFPaginator()
    window.show()
    sys.exit(app.exec())
