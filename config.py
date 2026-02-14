"""
Configuration file for Steel Drawing Checker.
Customize paths and patterns here.
"""

import os

# ============================================================================
# PATH CONFIGURATION
# ============================================================================
# Set these to match your system. Tesseract and Poppler must be installed.

# Tesseract OCR path
# Windows example: r'C:\Program Files\Tesseract-OCR\tesseract.exe'
# macOS example: '/usr/local/bin/tesseract'
# Linux example: '/usr/bin/tesseract'
TESSERACT_PATH = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Poppler path (for pdf2image)
# Windows example: r'C:\Program Files\poppler\Library\bin'
# macOS/Linux: typically in PATH, set to None or empty string if in PATH
POPPLER_PATH = r'C:\Program Files\poppler\Library\bin'

# ============================================================================
# OCR SETTINGS
# ============================================================================
DPI_CONVERSION = 150  # DPI for PDF to image conversion
LANGUAGE = 'eng'      # Tesseract language code

# ============================================================================
# PIECEMARK EXTRACTION PATTERNS
# ============================================================================
# Regex pattern for piecemark identification
# Matches patterns like: B123, C12, PL10x200, B1A, B001, etc.
# Adjust based on your Tekla naming conventions

PIECEMARK_PATTERN = r'\b([A-Z]{1,3}\d{1,4}(?:[A-Z]|\d)?(?:x\d+)?)\b'

# Dimension pattern: matches patterns like "100mm", "50 mm", "100x200"
DIMENSION_PATTERN = r'\d{2,4}\s*(?:mm|x\d+)'

# Date pattern: matches dd/mm/yyyy, dd-mm-yyyy, or just DATE keyword
DATE_PATTERN = r'(?:DATE|(?:\d{2}[/-]\d{2}[/-]\d{4}))'

# ============================================================================
# TEMPORARY FILES
# ============================================================================
TEMP_DIR = os.path.join(os.path.dirname(__file__), 'temp')

# ============================================================================
# UI SETTINGS
# ============================================================================
APP_TITLE = "Steel Drawing Checker"
APP_LAYOUT = "wide"

# Match options shown to user
MATCH_OPTIONS = [
    "Assembly vs GA",
    "Assembly vs Single-part",
    "Assembly vs Design",
    "GA vs Design",
    "Single-part vs Design",
]

# Mapping: match_option -> (source_category, target_category)
MATCH_MAPPING = {
    "Assembly vs GA": ("assembly", "ga"),
    "Assembly vs Single-part": ("assembly", "single_part"),
    "Assembly vs Design": ("assembly", "design"),
    "GA vs Design": ("ga", "design"),
    "Single-part vs Design": ("single_part", "design"),
}

# ============================================================================
# CSV/EXCEL EXPORT SETTINGS
# ============================================================================
PIECEMARK_COMPARISON_COLUMNS = [
    "Piecemark",
    "Found_in_source",
    "Source_drawings",
    "Found_in_target",
    "Target_drawings",
]

DRAWING_STATUS_COLUMNS = [
    "Drawing_name",
    "Category",
    "Has_date",
    "Has_dimensions",
    "Total_piecemarks",
]
