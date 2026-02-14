# PIP INSTALL COMMANDS - Steel Drawing Checker

## All-in-One Installation

Copy and paste this command to install all dependencies at once:

```bash
pip install -r requirements.txt
```

---

## Individual Package Installation

If `pip install -r requirements.txt` doesn't work, install packages individually:

```bash
pip install streamlit==1.28.1
pip install pandas==2.1.1
pip install pdf2image==1.16.3
pip install pytesseract==0.3.10
pip install opencv-python==4.8.1.78
pip install Pillow==10.0.1
pip install openpyxl==3.1.2
pip install numpy==1.24.3
```

Or all at once (same line):

```bash
pip install streamlit==1.28.1 pandas==2.1.1 pdf2image==1.16.3 pytesseract==0.3.10 opencv-python==4.8.1.78 Pillow==10.0.1 openpyxl==3.1.2 numpy==1.24.3
```

---

## What Each Package Does

| Package | Version | Purpose |
|---------|---------|---------|
| **streamlit** | 1.28.1 | Web framework for UI |
| **pandas** | 2.1.1 | Data manipulation and tables |
| **pdf2image** | 1.16.3 | Convert PDFs to images |
| **pytesseract** | 0.3.10 | Python wrapper for Tesseract OCR |
| **opencv-python** | 4.8.1.78 | Image processing (preprocessing) |
| **Pillow** | 10.0.1 | Image library and support |
| **openpyxl** | 3.1.2 | Excel file creation |
| **numpy** | 1.24.3 | Numerical operations |

---

## System Dependencies (Non-Python)

These must be installed separately and are NOT Python packages:

### Tesseract-OCR

**Windows:**
- Download: https://github.com/UB-Mannheim/tesseract/wiki
- Run installer → Default installation
- Path: `C:\Program Files\Tesseract-OCR\tesseract.exe`

**macOS:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### Poppler

**Windows:**
- Download: https://github.com/oschwartz10612/poppler-windows/releases/
- Extract to: `C:\Program Files\poppler\`
- Path: `C:\Program Files\poppler\Library\bin`

**macOS:**
```bash
brew install poppler
```

**Linux:**
```bash
sudo apt-get install poppler-utils
```

---

## Verification

After installation, verify everything works:

```bash
# Test all Python packages
python test_setup.py

# Or test individually
python -c "import streamlit; print('streamlit OK')"
python -c "import pandas; print('pandas OK')"
python -c "import pdf2image; print('pdf2image OK')"
python -c "import pytesseract; print('pytesseract OK')"
python -c "import cv2; print('opencv OK')"
python -c "from PIL import Image; print('pillow OK')"
python -c "import openpyxl; print('openpyxl OK')"
python -c "import numpy; print('numpy OK')"

# Test Tesseract (if installed)
tesseract --version

# Test Poppler (if installed)
pdftoppm -v
```

---

## Troubleshooting

### "pip: command not found"

Your Python installation might not have pip. Try:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### "Permission denied"

On macOS/Linux, you might need `sudo`:

```bash
sudo pip install -r requirements.txt
```

Or use a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# or
.\venv\Scripts\Activate.ps1  # Windows

pip install -r requirements.txt
```

### "Could not find a version"

Make sure you're using the exact version numbers from requirements.txt. Or install latest:

```bash
pip install streamlit pandas pdf2image pytesseract opencv-python Pillow openpyxl numpy
```

### "ModuleNotFoundError" when running app

Try upgrading pip and reinstalling:

```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

---

## Virtual Environment (Recommended)

Create an isolated Python environment:

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
.\venv\Scripts\Activate.ps1
# macOS/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt

# When done, deactivate:
deactivate
```

---

## Quick Reference

```bash
# One-liner to install everything
pip install -r requirements.txt

# Check what's installed
pip list

# Show package versions
pip show streamlit

# Upgrade a package
pip install --upgrade streamlit

# Uninstall a package
pip uninstall streamlit
```

---

## Complete Fresh Install

If you have issues, try a complete clean reinstall:

```bash
# Remove existing packages
pip uninstall streamlit pandas pdf2image pytesseract opencv-python Pillow openpyxl numpy -y

# Upgrade pip first
pip install --upgrade pip

# Reinstall from requirements
pip install -r requirements.txt

# Verify
python test_setup.py
```

---

## Platform-Specific Notes

### Windows

```powershell
# Use python or python3 (both usually work)
python -m pip install -r requirements.txt

# Or with full path
C:\Users\YourUsername\AppData\Local\Programs\Python\Python310\Scripts\pip install -r requirements.txt
```

### macOS

```bash
# Might need to use python3
python3 -m pip install -r requirements.txt

# Or with Homebrew Python
pip3 install -r requirements.txt
```

### Linux

```bash
# Usually requires python3
python3 -m pip install -r requirements.txt

# Or with apt-installed python
pip3 install -r requirements.txt
```

---

## Summary

| Task | Command |
|------|---------|
| Install all | `pip install -r requirements.txt` |
| Install one | `pip install streamlit==1.28.1` |
| Check version | `pip show streamlit` |
| List all | `pip list` |
| Upgrade | `pip install --upgrade streamlit` |
| Test setup | `python test_setup.py` |
| Clean reinstall | `pip uninstall -y streamlit ... && pip install -r requirements.txt` |

---

**Need help?** Check `INSTALL_GUIDE.md` for detailed troubleshooting.
