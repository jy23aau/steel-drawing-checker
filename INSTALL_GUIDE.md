# Steel Drawing Checker - Visual Installation Guide

## Windows Installation (Step-by-Step with Screenshots)

### Step 1: Download Tesseract-OCR

1. Go to: https://github.com/UB-Mannheim/tesseract/wiki
2. Download the **latest Windows installer** (e.g., `tesseract-ocr-w64-setup-v5.x.x.exe`)
3. Run the installer
4. Click "Next" through all dialogs (default installation is fine)
5. Default install location: `C:\Program Files\Tesseract-OCR`

**Remember the path:** You'll need this in Step 4.

---

### Step 2: Download Poppler

1. Go to: https://github.com/oschwartz10612/poppler-windows/releases/
2. Download the **latest release** (look for file like `Release-22.04.0-0.zip` or newer)
3. Extract the ZIP file:
   - Right-click the ZIP → "Extract All"
   - Extract to: `C:\Program Files\` (create folder if needed)
4. After extraction, you should have: `C:\Program Files\poppler\Library\bin\`

**Remember the path:** `C:\Program Files\poppler\Library\bin`

---

### Step 3: Open Project Folder in VS Code

1. Open VS Code
2. File → Open Folder
3. Navigate to: `c:\AI project\checker tool`
4. Click "Select Folder"

---

### Step 4: Configure Paths

1. In VS Code, open file: `config.py`
2. Find lines 8-17 (PATH CONFIGURATION section)
3. Update these two lines to match your installation:

```python
# Line 12 - Update this path
TESSERACT_PATH = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Line 16 - Update this path
POPPLER_PATH = r'C:\Program Files\poppler\Library\bin'
```

4. Save the file (Ctrl+S)

**Common Windows paths:**
```
Tesseract (if installed elsewhere):
  r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'  (32-bit)
  r'D:\Tesseract-OCR\tesseract.exe'  (custom drive)

Poppler (if extracted to different location):
  r'D:\Tools\poppler\Library\bin'  (custom location)
```

---

### Step 5: Install Python Packages

1. In VS Code, open Terminal: `Ctrl + ` `
2. You should be in: `c:\AI project\checker tool`
3. Run command:
```powershell
pip install -r requirements.txt
```

4. Wait for installation to complete (takes 1-2 minutes)
5. You should see: `Successfully installed streamlit pandas pdf2image ...`

---

### Step 6: Validate Installation (Optional)

1. In Terminal, run:
```powershell
python test_setup.py
```

2. You should see:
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
✅ All checks passed! You can now run: streamlit run app.py
```

If you see warnings or errors, review Step 1-4 above.

---

### Step 7: Run the App! 🚀

1. In Terminal, run:
```powershell
streamlit run app.py
```

2. Wait for message: `You can now view your Streamlit app in your browser.`
3. Browser automatically opens at: `http://localhost:8501`
4. You should see the beautiful Steel Drawing Checker UI!

---

## Troubleshooting

### "tesseract is not installed or cannot be found"

**Problem**: The path in config.py is wrong.

**Solution:**
1. Open File Explorer
2. Navigate to: `C:\Program Files\`
3. Look for folder: `Tesseract-OCR`
4. Open it → find file: `tesseract.exe`
5. Copy full path and paste into config.py line 12

**Example**: If you see `C:\Program Files\Tesseract-OCR\tesseract.exe` exists, use:
```python
TESSERACT_PATH = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

---

### "poppler is not installed"

**Problem**: The path in config.py is wrong or Poppler not extracted properly.

**Solution:**
1. Check if Poppler is extracted
   - Open File Explorer → `C:\Program Files\`
   - Do you see folder: `poppler`? If not, extract the ZIP again
2. Navigate into: `C:\Program Files\poppler\Library\bin`
3. You should see files like: `pdftoppm.exe`, `pdfimages.exe`, etc.
4. If files exist, update config.py line 16:
```python
POPPLER_PATH = r'C:\Program Files\poppler\Library\bin'
```

---

### "No module named 'streamlit'"

**Problem**: Python packages not installed.

**Solution:**
1. Make sure you're in the right folder: `c:\AI project\checker tool`
2. Run again:
```powershell
pip install -r requirements.txt
```
3. Wait for completion
4. Try running: `streamlit run app.py`

---

### "OCR returns blank text"

**Problem**: PDF image quality is too low for OCR.

**Solution:**
1. Open `config.py`
2. Find line 25: `DPI_CONVERSION = 150`
3. Change to: `DPI_CONVERSION = 200` or `300`
4. Save file
5. Try processing again

**Note**: Higher DPI = better quality but slower processing

---

### "Blank browser window"

**Problem**: Streamlit didn't load properly.

**Solution:**
1. Check Terminal for errors
2. Press `Ctrl+C` to stop
3. Close browser tab
4. Run again: `streamlit run app.py`
5. Wait 5-10 seconds for page to load

---

## macOS Installation

If you're on macOS, the process is similar but easier:

```bash
# Install Tesseract and Poppler
brew install tesseract poppler

# In config.py, set paths to (usually in system PATH):
TESSERACT_PATH = '/usr/local/bin/tesseract'  (or leave empty)
POPPLER_PATH = ''  (or '/usr/local/bin')

# Install Python packages
pip install -r requirements.txt

# Run app
streamlit run app.py
```

---

## Linux Installation

```bash
# Install Tesseract and Poppler
sudo apt-get install tesseract-ocr poppler-utils

# In config.py, set paths to:
TESSERACT_PATH = '/usr/bin/tesseract'  (or leave empty)
POPPLER_PATH = ''  (or '/usr/bin')

# Install Python packages
pip install -r requirements.txt

# Run app
streamlit run app.py
```

---

## Quick Checklist

Before you start, make sure:

- [ ] Python 3.10+ installed (check: `python --version`)
- [ ] VS Code installed
- [ ] Project folder open in VS Code
- [ ] Tesseract-OCR downloaded and installed
- [ ] Poppler downloaded and extracted
- [ ] Paths updated in `config.py`
- [ ] Python packages installed (`pip install -r requirements.txt`)
- [ ] Test validation passed (`python test_setup.py`)
- [ ] App running (`streamlit run app.py`)

---

## You're All Set! 🎉

Once you see the Steel Drawing Checker UI in your browser, you're ready to:
1. Upload Tekla PDFs
2. Choose comparison options
3. Run checks
4. Download results

Enjoy! Questions? Check README.md for detailed documentation.

---

**Happy checking!** 🏗️
