import os
import fitz


def number_pdfs(pdf_paths: list[str]) -> None:
    if not pdf_paths:
        raise ValueError("Список PDF пуст")

    total_pages = 0
    docs = []

    for path in pdf_paths:
        doc = fitz.open(path)
        docs.append(doc)
        total_pages += doc.page_count

    global_page_number = 1

    for idx, doc in enumerate(docs):
        for page_index in range(doc.page_count):
            page = doc[page_index]

            if global_page_number > 1:
                text = f"{global_page_number} / {total_pages}"
                rect = page.rect
                page.insert_text(
                    (rect.width - 120, rect.height - 30),
                    text,
                    fontsize=12,
                    color=(0, 0, 0)
                )

            global_page_number += 1

        base, _ = os.path.splitext(pdf_paths[idx])
        doc.save(f"{base}_numbered.pdf")
        doc.close()
