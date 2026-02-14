# 🚀 START HERE - Steel Drawing Checker

Welcome! This file will get you up and running in **under 10 minutes**.

---

## ⚡ Super Quick Start (5 minutes)

### 1️⃣ Install External Tools (3 min)

**Windows:**
- **Tesseract**: Download from https://github.com/UB-Mannheim/tesseract/wiki and run installer
- **Poppler**: Download from https://github.com/oschwartz10612/poppler-windows/releases/ and extract to `C:\Program Files\`

**macOS:**
```bash
brew install tesseract poppler
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr poppler-utils
```

### 2️⃣ Update Paths (1 min)

Edit `config.py` lines 12 and 16:
```python
TESSERACT_PATH = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
POPPLER_PATH = r'C:\Program Files\poppler\Library\bin'
```

### 3️⃣ Install Python Packages (1 min)

Open Terminal in VS Code (`Ctrl+` `) and run:
```powershell
pip install -r requirements.txt
```

### 4️⃣ Run the App!

```powershell
streamlit run app.py
```

✅ Done! Browser opens at `http://localhost:8501`

---

## 📚 Documentation Files

| File | Purpose | Read If... |
|------|---------|-----------|
| **SETUP.md** | Quick setup guide | You want a concise walkthrough |
| **INSTALL_GUIDE.md** | Detailed Windows setup with screenshots | You're new to Tesseract/Poppler |
| **README.md** | Complete documentation | You want to understand everything |
| **PROJECT_SUMMARY.md** | Architecture and features | You want to extend the app |

---

## ⚙️ Configuration

The only thing you **must** configure is paths in `config.py`:

```python
# Line 12: Path to Tesseract executable
TESSERACT_PATH = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Line 16: Path to Poppler bin folder
POPPLER_PATH = r'C:\Program Files\poppler\Library\bin'
```

**Everything else has sensible defaults**, but you can customize:
- Piecemark pattern (line 28)
- OCR language (line 26)
- PDF DPI (line 25)
- Dimension patterns (line 31)

---

## 🎯 How to Use the App

1. **Upload PDFs** → Click upload boxes for each category
2. **Select Comparison** → Choose "Assembly vs GA" or other option
3. **Run Checks** → Click the big blue button
4. **View Results** → See summary, tables, and download reports
5. **Export** → Download as CSV or Excel

---

## ✅ Validation Checklist

Before running the app:

```bash
# Test that everything is installed
python test_setup.py
```

Expected output:
```
✅ Streamlit: OK
✅ Pandas: OK
✅ pdf2image: OK
✅ pytesseract: OK
✅ OpenCV: OK
✅ Pillow: OK
✅ openpyxl: OK
✅ NumPy: OK
✅ Tesseract: C:\Program Files\Tesseract-OCR\tesseract.exe
✅ Poppler: C:\Program Files\poppler\Library\bin
✅ All checks passed!
```

If you see errors:
- ❌ Tesseract not found → Check Windows installation or path in config.py
- ❌ Poppler not found → Verify extracted path or update config.py
- ❌ Module not found → Run `pip install -r requirements.txt`

---

## 🆘 Troubleshooting

| Problem | Quick Fix |
|---------|-----------|
| Tesseract not found | Update `TESSERACT_PATH` in config.py |
| Poppler not found | Update `POPPLER_PATH` in config.py, verify extraction |
| Blank OCR text | Increase `DPI_CONVERSION` to 200-300 in config.py |
| Piecemarks not detected | Adjust `PIECEMARK_PATTERN` in config.py for your format |
| Slow processing | Reduce `DPI_CONVERSION` or split large PDFs |
| Streamlit not found | Run `pip install -r requirements.txt` |

---

## 📁 Project Structure

```
checker tool/
├── app.py              ← Run this: streamlit run app.py
├── config.py           ← Edit this (paths and settings)
├── requirements.txt    ← pip install -r requirements.txt
├── test_setup.py       ← Test with: python test_setup.py
│
├── core/               ← Processing modules (don't edit usually)
│   ├── pdf_reader.py
│   ├── ocr_utils.py
│   ├── piecemark_extractor.py
│   └── checks.py
│
└── utils/              ← Helper modules (don't edit usually)
    └── file_utils.py
```

---

## 🎨 Features You Get

✅ Upload 4 drawing categories  
✅ Compare piecemarks between categories  
✅ Check for dates and dimensions  
✅ Export results as CSV or Excel  
✅ Beautiful, responsive web UI  
✅ Color-coded results tables  
✅ Error handling and validation  
✅ Session state for fast re-runs  
✅ Production-ready code  

---

## 💡 Tips & Tricks

### Customize Piecemark Pattern

Edit line 28 in `config.py` to match your mark format:

```python
# Current pattern: B123, C12, PL10x200, B1A
PIECEMARK_PATTERN = r'\b([A-Z]{1,3}\d{1,4}(?:[A-Z]|\d)?(?:x\d+)?)\b'

# Only numeric marks: 001, 002, 1001
PIECEMARK_PATTERN = r'\b(\d{3,4})\b'

# Include lowercase: b123, c12, Pl10x200
PIECEMARK_PATTERN = r'\b([A-Za-z]{1,3}\d{1,4})\b'

# Custom format: Use https://regex101.com to test your pattern
```

### Better OCR Quality

```python
# In config.py, increase DPI:
DPI_CONVERSION = 200  # Was 150, now 200 for better quality
# Note: Slower processing but better text extraction
```

### Different Languages

```python
# In config.py, change language:
LANGUAGE = 'fra'  # French
LANGUAGE = 'deu'  # German
LANGUAGE = 'ces'  # Czech
# Only works if Tesseract language pack is installed
```

---

## 🚀 Next Steps

1. **Right now**: Update paths in config.py
2. **Next**: Run `python test_setup.py` to validate
3. **Then**: Run `streamlit run app.py`
4. **Finally**: Upload test PDF and verify it works

---

## 📖 Want More Details?

- **Setup walkthrough** → Read `SETUP.md`
- **Installation with screenshots** → Read `INSTALL_GUIDE.md`
- **Full documentation** → Read `README.md`
- **Architecture details** → Read `PROJECT_SUMMARY.md`

---

## 🎉 You're Ready!

The app is **production-ready** and waiting for you. Just:

1. Install Tesseract and Poppler
2. Update paths in `config.py`
3. Run: `streamlit run app.py`

That's it! Enjoy your Steel Drawing Checker! 🏗️

---

**Questions?** Check the relevant documentation file above or review `config.py` comments.

**Built with** ❤️ **Streamlit, Python, Tesseract-OCR, Poppler**
