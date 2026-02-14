# Steel Drawing Checker

A production-ready Streamlit web application for checking Tekla steel drawing PDFs. Verify piecemarks, dates, and dimensions across multiple drawing categories with a lovable, user-friendly interface.

## Features

✨ **Key Capabilities**
- Upload multiple Tekla PDF drawings organized by category (Assembly, Single-part, GA, Design)
- Compare piecemarks between drawing categories
- Check for presence of dates and dimensions in drawings
- OCR-based text extraction with automatic preprocessing
- Flexible regex-based piecemark extraction
- Export results as CSV or Excel
- Production-ready error handling and validation

## Prerequisites

### System Requirements
- Windows, macOS, or Linux
- Python 3.10 or higher
- VS Code (recommended)

### External Dependencies
Before running the app, you must install:

1. **Tesseract OCR** (required for text extraction)
   - **Windows**: Download installer from https://github.com/UB-Mannheim/tesseract/wiki
     - Run the installer (e.g., `tesseract-ocr-w64-setup-v5.x.x.exe`)
     - Default installs to: `C:\Program Files\Tesseract-OCR`
   - **macOS**: `brew install tesseract`
   - **Linux**: `sudo apt-get install tesseract-ocr`

2. **Poppler** (required for PDF to image conversion)
   - **Windows**: 
     - Download from https://github.com/oschwartz10612/poppler-windows/releases/
     - Extract to a folder (e.g., `C:\Program Files\poppler`)
   - **macOS**: `brew install poppler`
   - **Linux**: `sudo apt-get install poppler-utils`

## Installation

### 1. Clone or download this project
```bash
cd "c:\AI project\checker tool"
```

### 2. Create a Python virtual environment (optional but recommended)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies
```bash
pip install -r requirements.txt
```

## Configuration

### Set Tesseract and Poppler Paths

Edit `config.py` and update these variables based on your installation:

```python
# Tesseract path
TESSERACT_PATH = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Poppler path
POPPLER_PATH = r'C:\Program Files\poppler\Library\bin'
```

**Verify your paths:**
- Tesseract: Look for `tesseract.exe` file
- Poppler: Look for the `bin` folder containing `pdftoppm.exe` or similar

### Customize Piecemark Patterns (Optional)

In `config.py`, adjust the regex patterns if your piecemark format differs:

```python
# Current pattern matches: B123, C12, PL10x200, B1A, etc.
PIECEMARK_PATTERN = r'\b([A-Z]{1,3}\d{1,4}(?:[A-Z]|\d)?(?:x\d+)?)\b'
```

For example, if your marks include lowercase: `r'\b([A-Za-z]{1,3}\d{1,4})\b'`

## Running the App

### From VS Code Terminal

```powershell
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

### Quick Troubleshooting

- **"No module named 'streamlit'"**: Run `pip install -r requirements.txt`
- **"tesseract is not installed"**: Install Tesseract-OCR (see Prerequisites)
- **"poppler not found"**: Install Poppler or verify `POPPLER_PATH` in config.py
- **OCR returns blank text**: PDF images may be low quality; increase `DPI_CONVERSION` in config.py

## Project Structure

```
checker tool/
├── app.py                    # Main Streamlit application
├── config.py                 # Configuration (paths, patterns, settings)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── core/
│   ├── __init__.py
│   ├── pdf_reader.py        # PDF to image conversion
│   ├── ocr_utils.py         # OCR and text extraction
│   ├── piecemark_extractor.py # Piecemark regex extraction
│   └── checks.py            # Comparison and validation logic
└── utils/
    ├── __init__.py
    └── file_utils.py        # File handling utilities
```

## How It Works

### 1. Upload Phase
Users upload PDF drawings in four categories:
- Assembly / Detail drawings
- Single-part drawings
- GA (General Assembly) drawings
- Design drawings

### 2. Selection Phase
Users choose which categories to compare (e.g., "Assembly vs GA")

### 3. Processing Phase
For each PDF:
1. Convert pages to images (pdf2image)
2. Apply preprocessing (grayscale, Otsu threshold)
3. Extract text using Tesseract OCR
4. Clean extracted text
5. Extract piecemarks using regex
6. Check for dates and dimensions

### 4. Comparison Phase
- Build piecemark index (which marks appear in which drawings)
- Compare source marks against target marks
- Identify missing marks in target category
- Generate status report for each drawing

### 5. Results Phase
Display:
- Summary statistics (missing marks, missing dates/dimensions)
- Piecemark comparison table with color coding
- Drawing status table
- Download options (CSV, Excel)

## Usage Example

1. **Open the app**: Run `streamlit run app.py`
2. **Upload drawings**: 
   - Click "Assembly / Detail Drawings" and select 3-4 assembly PDFs
   - Click "GA Drawings" and select 2-3 GA PDFs
3. **Select match**: Choose "Assembly vs GA"
4. **Run checks**: Click the "Run Checks" button
5. **Review results**: 
   - See which assembly marks are missing from GA drawings
   - Check which drawings lack dates or dimensions
6. **Download**: Click CSV or Excel buttons to export results

## Customization

### Change OCR Language
In `config.py`:
```python
LANGUAGE = 'eng'  # Change to 'fra', 'deu', 'ces', etc.
```
Requires Tesseract language data installed.

### Adjust DPI for Better Quality
In `config.py`:
```python
DPI_CONVERSION = 150  # Increase to 200-300 for better quality (slower)
```

### Modify Piecemark Pattern
In `config.py`, adjust `PIECEMARK_PATTERN` to match your naming:
```python
# Example: Only numeric marks like 001, 002, etc.
PIECEMARK_PATTERN = r'\b(\d{3})\b'
```

### Change Dimension Detection
In `core/checks.py`, modify `check_has_dimensions()` function to add custom patterns.

## Performance Notes

- **First run**: May take longer (Tesseract initialization)
- **Large PDFs**: Processing time depends on page count and image complexity
- **Timeout**: If processing takes >5 minutes, consider:
  - Splitting PDFs into smaller files
  - Reducing `DPI_CONVERSION` in config.py
  - Pre-processing PDFs in Acrobat for better quality

## Advanced: Piecemark Pattern Guide

The regex `PIECEMARK_PATTERN` matches these examples:
- `B123` - Letter + numbers
- `C12` - Letter + numbers (shorter)
- `PL10x200` - Letter(s) + numbers + dimension
- `B1A` - Letter + number + letter
- `B001` - Letter + leading zeros

To match custom formats, regex basics:
- `[A-Z]` = uppercase letter
- `\d` = digit (0-9)
- `{1,3}` = 1 to 3 times
- `\b` = word boundary
- `?` = optional

Example: Match only 4-digit numeric marks like "0001":
```python
PIECEMARK_PATTERN = r'\b(\d{4})\b'
```

## Troubleshooting

### Tesseract Not Found
**Error**: `pytesseract.TesseractNotFoundError`

**Solution**: 
1. Verify Tesseract is installed
2. Update `TESSERACT_PATH` in config.py with absolute path
3. Test: Open Command Prompt, run `tesseract --version`

### Poppler Not Found
**Error**: `PDFPageCountError` or similar

**Solution**:
1. Verify Poppler is installed
2. Update `POPPLER_PATH` in config.py
3. Test: Check if `pdftoppm.exe` exists in Poppler bin folder

### Poor OCR Results
**Problem**: Text extraction returns garbled or incomplete text

**Solutions**:
- Increase `DPI_CONVERSION` to 200-300 in config.py
- Pre-process PDFs (improve scanned image quality)
- Check `LANGUAGE` setting matches PDF language
- Verify piecemark pattern is correct for your marks

### Missing Piecemarks
**Problem**: Piecemarks aren't detected even though they're in the PDF

**Solutions**:
- Check `PIECEMARK_PATTERN` in config.py matches your format
- View extracted text by adding debug prints in `ocr_utils.py`
- Adjust regex pattern to be more permissive

## API Reference (for advanced users)

### Core Functions

**pdf_reader.py**
```python
pdf_to_images(pdf_input: Union[str, Path, bytes]) -> List[Image]
```
Convert PDF to images.

**ocr_utils.py**
```python
image_to_text(image: Image) -> str
extract_text_from_pdf_images(images: List[Image]) -> str
```
Extract text from images with OCR.

**piecemark_extractor.py**
```python
extract_piecemarks(text: str) -> Set[str]
build_piecemark_index(files: List, file_names: List) -> Dict[str, List[str]]
```
Extract and index piecemarks.

**checks.py**
```python
analyze_drawing_file(file_input, file_name) -> Dict
compare_piecemarks(source_index, target_index) -> DataFrame
check_has_date(text: str) -> bool
check_has_dimensions(text: str) -> bool
```
Analysis and comparison functions.

## Future Enhancements

Potential additions:
- Database storage for historical reports
- Batch processing of drawing archives
- Custom regex builder UI
- Mark-specific quality metrics
- API endpoint for automated checks
- Multi-language support UI
- Drawing thumbnail preview

## Support

For issues or questions:
1. Check `config.py` paths (most common issue)
2. Review error messages in Streamlit output
3. Check OCR quality by examining extracted text
4. Verify Tesseract and Poppler installation

## License

Created for internal use. Adapt as needed for your organization.

---

**Last Updated**: February 2026
**Version**: 1.0
**Built with**: Streamlit, Python 3.10+, Tesseract OCR, Poppler
