# Numerator by VB

Numerator is a desktop app that adds continuous page numbers across multiple PDF files. It was originally built for clinical study reports and can also be used for appendices, reports, and other sets of PDFs that need a single page sequence.

## Download

Choose your build from the [v1.0.2 release](https://github.com/benjaminbanko/numerator/releases/tag/v1.0.2). The packaged app includes Python and its dependencies.

| Platform | Download |
| --- | --- |
| macOS with an Apple M-series chip | [Apple Silicon ZIP](https://github.com/benjaminbanko/numerator/releases/download/v1.0.2/PDF-Numerator-Mac-Apple-Silicon.zip) |
| macOS with an Intel processor | [Intel Mac ZIP](https://github.com/benjaminbanko/numerator/releases/download/v1.0.2/PDF-Numerator-Mac-Intel.zip) |
| 64-bit Windows on an Intel or AMD processor | [Windows x64 ZIP](https://github.com/benjaminbanko/numerator/releases/download/v1.0.2/PDF-Numerator-Windows-x64.zip) |

On a Mac, check **Apple menu → About This Mac** to see which chip or processor you have.

### macOS

1. Extract the ZIP and open `PDF Numerator.app`.
2. If macOS blocks the first launch, try opening the app once, then go to **System Settings → Privacy & Security → Open Anyway**. The macOS builds are not notarized by Apple.

### Windows

1. Right-click the ZIP and choose **Extract All**.
2. Open `PDF-Numerator.exe` from the extracted folder.

## Number your PDFs

The interface uses Russian labels.

1. Click **Добавить PDF** (Add PDFs) and select your files.
2. Select a file and use **↑** or **↓** to change its position. Use **Удалить** (Remove) to remove it from the list.
3. Click **Пронумеровать** (Number pages).
4. Look next to each original for a copy ending in `_numbered.pdf`. The originals keep their original names and contents.

### How numbering works

Numerator counts all pages across the files in the order shown in the list. It includes the first page in the total but leaves that page unnumbered. Every subsequent page gets a label in the form `page / total` near the lower-right corner.

For example, if `Report.pdf` has two pages and `Appendix.pdf` has three:

| Output | Page labels |
| --- | --- |
| `Report_numbered.pdf` | First page unnumbered, then `2 / 5` |
| `Appendix_numbered.pdf` | `3 / 5`, `4 / 5`, `5 / 5` |

The output remains split into separate PDFs. Processing runs locally on your computer.

## Run from source

The app is written in Python. It uses [PySide6](https://doc.qt.io/qtforpython-6/) for the desktop interface and [PyMuPDF](https://pymupdf.readthedocs.io/) to work with PDFs. The commands below use Python 3.14 and the dependency versions used for the packaged builds.

Clone the repository and open it:

```sh
git clone https://github.com/benjaminbanko/numerator.git
cd numerator
```

**macOS**

```sh
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install PyMuPDF==1.26.7 PySide6==6.10.1
python pdf_numerator.py
```

**Windows** (Command Prompt)

```bat
py -3.14 -m venv .venv
.venv\Scripts\python.exe -m pip install PyMuPDF==1.26.7 PySide6==6.10.1
.venv\Scripts\python.exe pdf_numerator.py
```

## Build a standalone app

Build on the target operating system. For a Mac build, use a Python environment that matches the target Mac architecture.

**macOS** (with the environment above activated)

```sh
python -m pip install PyInstaller==6.17.0 pyinstaller-hooks-contrib==2025.11
python -m PyInstaller --noconfirm --windowed --icon Numerator.icns --name "PDF Numerator" pdf_numerator.py
ditto -c -k --sequesterRsrc --keepParent "dist/PDF Numerator.app" "PDF-Numerator-Mac.zip"
```

**Windows x64** (with 64-bit Python)

```bat
.venv\Scripts\python.exe -m pip install PyInstaller==6.17.0 pyinstaller-hooks-contrib==2025.11
.venv\Scripts\python.exe -m PyInstaller --noconfirm --onefile --windowed --icon Numerator.ico --name PDF-Numerator pdf_numerator.py
```

The Windows executable is saved as `dist\PDF-Numerator.exe`. Repository maintainers can also run [Build Numerator for Windows](https://github.com/benjaminbanko/numerator/actions/workflows/build-windows.yml) from the **Actions** tab and download the ZIP from the run's **Artifacts** section.

## Report a problem

Open an issue on the [GitHub Issues page](https://github.com/benjaminbanko/numerator/issues). Include your operating system, the build you downloaded, what you did, and what happened. If a sample would help reproduce the issue, attach a PDF you can share publicly.
