# Quick Setup Guide - Steel Drawing Checker

Get the app running in 5 minutes.

## Step 1: Install System Dependencies (5 min)

### Windows
**Install Tesseract:**
1. Download: https://github.com/UB-Mannheim/tesseract/wiki
2. Run installer → Next → Next → Install
3. Default path: `C:\Program Files\Tesseract-OCR`

**Install Poppler:**
1. Download: https://github.com/oschwartz10612/poppler-windows/releases/
2. Extract to: `C:\Program Files\poppler` (create folder if needed)

### macOS
```bash
brew install tesseract poppler
```

### Linux
```bash
sudo apt-get install tesseract-ocr poppler-utils
```

## Step 2: Install Python Packages (2 min)

Open PowerShell in your project folder:

```powershell
pip install -r requirements.txt
```

## Step 3: Configure Paths (1 min)

Open `config.py` and verify these paths match your installation:

```python
# Windows example (adjust if installed elsewhere)
TESSERACT_PATH = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
POPPLER_PATH = r'C:\Program Files\poppler\Library\bin'
```

**Find your paths:**
- Tesseract: Search for `tesseract.exe` on your computer
- Poppler: Look for the `poppler/Library/bin` folder

## Step 4: Run the App (1 min)

In PowerShell:
```powershell
streamlit run app.py
```

Browser opens automatically at `http://localhost:8501`

## Done! ✅

Upload PDFs and start checking!

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "tesseract not found" | Update `TESSERACT_PATH` in config.py |
| "poppler not found" | Update `POPPLER_PATH` in config.py or install poppler |
| "No module named streamlit" | Run `pip install -r requirements.txt` again |
| Blank text from OCR | Increase `DPI_CONVERSION` to 200 in config.py |

## Next Steps

1. Read `README.md` for detailed documentation
2. Adjust `PIECEMARK_PATTERN` in `config.py` if needed for your mark format
3. Try a sample PDF to test the setup

Happy checking! 🏗️
