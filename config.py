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
# Regex pattern for piecemark identification (UK Steel Detailing Standard)
# Matches patterns like: B123, C12, PL10x200, B1A, B001, etc.
# Also matches job member notation like: JOB/001, JOB001
# Adjust based on your Tekla naming conventions

PIECEMARK_PATTERN = r'\b(?:(?:JOB[/\-]?)?[A-Z]{1,3}\d{1,4}(?:[A-Z]|\d)?(?:x\d+)?)\b'

# UK Steel Detailing Standards - Title Block Elements
TITLE_BLOCK_KEYWORDS = [
    'DRAWING NUMBER', 'DWG NO', 'DWGNO', 'DRAWING',
    'REVISION', 'REV', 'REVNO',
    'DATE', 'ISSUE DATE', 'DRAWN DATE',
    'SCALE', 'DRAWN AT',
    'DRAWN BY', 'DRAUGHTSMAN',
    'CHECKED BY', 'CHECKER', 'APPROVED BY'
]

# UK Steel Member Notations
UK_MEMBER_TYPES = {
    'UB': 'Universal Beam',
    'UC': 'Universal Column',
    'JOB': 'Job Member',
    'PFC': 'Parallel Flange Channel',
    'RHS': 'Rectangular Hollow Section',
    'CHS': 'Circular Hollow Section',
    'ANGLE': 'Angle Iron',
    'PLATE': 'Plate'
}

# Dimension pattern: matches UK standard metric and imperial
DIMENSION_PATTERN = r'(?:\d{2,4}\s*mm|\d+\s*[xX]\s*\d+|[ØØ∅]\d+|M\d{2,3}|HSFG|Grade\s*(?:8\.8|10\.9))'

# Date pattern: UK standard DD/MM/YYYY or text format
DATE_PATTERN = r'(?:DATE|ISSUE\s*DATE|REV\s*DATE)\s*[\:\-]?\s*(?:\d{1,2}[/-]\d{1,2}[/-]\d{4}|(?:JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)\s+\d{4})'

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
