"""
Checking and comparison logic for drawings.
"""

import re
from typing import Dict, List, Set, Tuple
import pandas as pd
import config
from core.pdf_reader import pdf_to_images
from core.ocr_utils import extract_text_from_pdf_images
from core.piecemark_extractor import extract_piecemarks, build_piecemark_index


def check_has_date(text: str) -> bool:
    """
    Check if text contains a valid date in the title block (UK Standard).
    
    UK Steel Detailing Standards: Drawing must have issue date in DD/MM/YYYY format
    
    Looks for:
    - "DATE" or "ISSUE DATE" keyword
    - Date pattern (DD/MM/YYYY - UK standard)
    - Common date variations
    
    Args:
        text: Extracted OCR text
        
    Returns:
        True if valid date found, False otherwise
    """
    # Check for DATE or ISSUE DATE keyword
    if re.search(r'\b(DATE|ISSUE\s*DATE|REV\s*DATE|DRAWN\s*DATE)\b', text, re.IGNORECASE):
        # Verify it has actual date value following it
        if re.search(r'\b(DATE|ISSUE\s*DATE|REV\s*DATE)\b\s*[\:\-]?\s*\d{1,2}[/-]\d{1,2}[/-]\d{4}', text, re.IGNORECASE):
            return True
    
    # Check for date pattern in UK format (DD/MM/YYYY - preferred)
    if re.search(r'\b(?:0?[1-9]|[12]\d|3[01])[/-](?:0?[1-9]|1[0-2])[/-](?:19|20)\d{2}\b', text):
        return True
    
    # Check for text date format (e.g., "14 February 2026", "FEB 2026")
    if re.search(r'\b(?:January|February|March|April|May|June|July|August|September|October|November|December|JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)\s+(?:19|20)\d{2}\b', text, re.IGNORECASE):
        return True
    
    return False


def check_has_dimensions(text: str) -> bool:
    """
    Check if text contains dimension information (UK Steel Detailing Standards).
    
    UK Steel Detailing Standards require:
    - All members must be dimensioned
    - Dimensions in mm or inches
    - Typical patterns: 100mm, 50 x 50, Ø25, etc.
    
    Looks for patterns like:
    - "100mm", "50 mm" (metric)
    - "100x200", "50X50" (member dimensions)
    - "Ø50", "Ø12.5" (diameter notation)
    - Imperial: "2\"", "3/4\"" (if applicable)
    
    Args:
        text: Extracted OCR text
        
    Returns:
        True if dimensions found, False otherwise
    """
    # Check for metric dimensions: "XXmm" or "XX mm"
    if re.search(r'\d{2,4}\s*mm\b', text, re.IGNORECASE):
        return True
    
    # Check for member dimensions: "XX x YY" or "XXxYY" (e.g., "100x200", "50 x 50")
    if re.search(r'\d+\s*[xX]\s*\d+', text):
        return True
    
    # Check for diameter notation (e.g., "Ø50", "Ø12.5", "Dia 50")
    if re.search(r'[ØØ∅]\s*\d+(?:\.\d+)?', text) or re.search(r'\bDIA(?:METER)?\s+\d+', text, re.IGNORECASE):
        return True
    
    # Check for radius notation (e.g., "R50", "Rad 25")
    if re.search(r'\bR\d+(?:\.\d+)?\b', text) or re.search(r'\bRAD(?:IUS)?\s+\d+', text, re.IGNORECASE):
        return True
    
    # Check for imperial dimensions (e.g., "2\"", "3/4\"")
    if re.search(r'\d+(?:\s*[/-]\d+)?\s*["\']', text):
        return True
    
    # Check for angles (e.g., "45°", "30 deg", "Ø45°")
    if re.search(r'\d+\s*(?:°|deg|degree)', text, re.IGNORECASE):
        return True
    
    return False


def check_title_block_completeness(text: str) -> Dict[str, bool]:
    """
    Check UK Steel Detailing Standards for title block completeness.
    
    UK Standard requires:
    - Drawing number
    - Revision number
    - Date
    - Scale
    - Drawn by
    - Checked by
    
    Args:
        text: Extracted OCR text
        
    Returns:
        Dict with presence of each title block element
    """
    checks = {
        "has_drawing_number": bool(re.search(r'\b(?:DWG|DRAWING|DWGNO|DRG)\s*(?:NO|NUMBER|#)?\s*[\:\-]?\s*[A-Z0-9\-\.]+', text, re.IGNORECASE)),
        "has_revision": bool(re.search(r'\b(?:REV|REVISION|REVNO)\s*(?:NO|NUMBER)?\s*[\:\-]?\s*[A-Z0-9]+', text, re.IGNORECASE)),
        "has_date": check_has_date(text),
        "has_scale": bool(re.search(r'\b(?:SCALE|DRAWN\s*AT)\s*[\:\-]?\s*(?:1\s*:\s*\d+|NTS|FULL)', text, re.IGNORECASE)),
        "has_drawn_by": bool(re.search(r'\b(?:DRAWN|DRAWN\s*BY|DRAUGHTSMAN)\s*[\:\-]?', text, re.IGNORECASE)),
        "has_checked_by": bool(re.search(r'\b(?:CHECKED|CHECKED\s*BY|CHECKER)\s*[\:\-]?', text, re.IGNORECASE)),
    }
    return checks


def check_member_notation(text: str) -> Dict[str, bool]:
    """
    Check if drawing uses proper UK steel member notation.
    
    UK Standard notations:
    - UB (Universal Beam)
    - UC (Universal Column)
    - JOB (Job member)
    - PFC (Parallel Flange Channel)
    - RHS (Rectangular Hollow Section)
    - CHS (Circular Hollow Section)
    - Angle Iron notation
    
    Args:
        text: Extracted OCR text
        
    Returns:
        Dict with presence of member types
    """
    checks = {
        "has_ub_members": bool(re.search(r'\bUB\b', text, re.IGNORECASE)),
        "has_uc_members": bool(re.search(r'\bUC\b', text, re.IGNORECASE)),
        "has_job_members": bool(re.search(r'\bJOB\b', text, re.IGNORECASE)),
        "has_pfc_members": bool(re.search(r'\bPFC\b', text, re.IGNORECASE)),
        "has_rhs_members": bool(re.search(r'\bRHS\b', text, re.IGNORECASE)),
        "has_chs_members": bool(re.search(r'\bCHS\b', text, re.IGNORECASE)),
        "has_angles": bool(re.search(r'\bANGLE\b', text, re.IGNORECASE)),
        "has_plates": bool(re.search(r'\bPLATE\b', text, re.IGNORECASE)),
    }
    return checks


def check_bolt_notation(text: str) -> Dict[str, any]:
    """
    Check for proper bolt and fastener notation (UK Standard).
    
    Args:
        text: Extracted OCR text
        
    Returns:
        Dict with bolt information
    """
    checks = {
        "has_bolt_sizes": bool(re.search(r'\bM\d{2,3}\b', text)),  # M10, M12, M16, etc.
        "has_bolt_grades": bool(re.search(r'\b(?:8\.8|10\.9|HSFG|HSFG\s*10\.9|Grade\s*(?:8\.8|10\.9))\b', text, re.IGNORECASE)),
        "has_weld_details": bool(re.search(r'\b(?:WELD|WELDED|WELDS|FILLET\s*WELD|BUTT\s*WELD)\b', text, re.IGNORECASE)),
        "has_hole_details": bool(re.search(r'\b(?:HOLE|HOLES|CLEARANCE|TOLERANCE)\b', text, re.IGNORECASE)),
    }
    return checks


def analyze_drawing_file(
    file_input,
    file_name: str,
) -> Dict:
    """
    Analyze a single drawing file comprehensively per UK Steel Detailing Standards.
    
    Checks:
    - Piecemarks
    - Title block completeness
    - Date and dimensions
    - Member notation
    - Bolt/weld details
    
    Args:
        file_input: File path or bytes from uploaded file
        file_name: Name of the drawing
        
    Returns:
        Dict with comprehensive analysis
    """
    try:
        # Convert PDF to images
        images = pdf_to_images(file_input)
        
        # Extract text from all pages
        text = extract_text_from_pdf_images(images)
        
        # Extract piecemarks
        piecemarks = extract_piecemarks(text)
        
        # Check for date and dimensions
        has_date = check_has_date(text)
        has_dimensions = check_has_dimensions(text)
        
        # UK Steel Detailing Standard checks
        title_block = check_title_block_completeness(text)
        member_notation = check_member_notation(text)
        bolt_notation = check_bolt_notation(text)
        
        # Calculate completeness score
        title_block_complete = sum(title_block.values())
        
        return {
            "name": file_name,
            "piecemarks": piecemarks,
            "has_date": has_date,
            "has_dimensions": has_dimensions,
            "total_piecemarks": len(piecemarks),
            "title_block_checks": title_block,
            "member_notation": member_notation,
            "bolt_notation": bolt_notation,
            "title_block_completeness": f"{title_block_complete}/6",
            "has_all_title_elements": title_block_complete >= 5,  # At least 5 of 6
        }
    except Exception as e:
        # Return error result
        return {
            "name": file_name,
            "piecemarks": set(),
            "has_date": False,
            "has_dimensions": False,
            "total_piecemarks": 0,
            "error": str(e),
            "title_block_checks": {},
            "member_notation": {},
            "bolt_notation": {},
            "title_block_completeness": "0/6",
            "has_all_title_elements": False,
        }


def compare_piecemarks(
    source_index: Dict[str, List[str]],
    target_index: Dict[str, List[str]],
) -> pd.DataFrame:
    """
    Compare piecemarks between source and target indexes.
    
    Args:
        source_index: Index from build_piecemark_index for source category
        target_index: Index from build_piecemark_index for target category
        
    Returns:
        DataFrame with comparison results
    """
    # Get all unique piecemarks from both indexes
    all_piecemarks = set(source_index.keys()) | set(target_index.keys())
    
    # If no piecemarks found, return empty dataframe with correct columns
    if not all_piecemarks:
        return pd.DataFrame(columns=[
            "Piecemark",
            "Found_in_source",
            "Source_drawings",
            "Found_in_target",
            "Target_drawings",
        ])
    
    rows = []
    for piecemark in sorted(all_piecemarks):
        found_in_source = piecemark in source_index
        found_in_target = piecemark in target_index
        
        source_drawings = "; ".join(source_index[piecemark]) if found_in_source else ""
        target_drawings = "; ".join(target_index[piecemark]) if found_in_target else ""
        
        rows.append({
            "Piecemark": piecemark,
            "Found_in_source": found_in_source,
            "Source_drawings": source_drawings,
            "Found_in_target": found_in_target,
            "Target_drawings": target_drawings,
        })
    
    df = pd.DataFrame(rows)
    return df


def build_drawing_status_report(
    analyses: Dict[str, List[Dict]],
) -> pd.DataFrame:
    """
    Build comprehensive report of drawing status per UK Steel Detailing Standards.
    
    Includes:
    - Drawing name and category
    - Date and dimensions presence
    - Piecemarks count
    - Title block completeness
    - Member notation presence
    - Bolt/weld details
    
    Args:
        analyses: Dict mapping category -> list of analysis dicts
        
    Returns:
        DataFrame with drawing status info
    """
    rows = []
    
    for category, analysis_list in analyses.items():
        for analysis in analysis_list:
            # Get title block score if available
            title_block_score = analysis.get("title_block_completeness", "0/6")
            title_block_complete = analysis.get("has_all_title_elements", False)
            
            # Count member types found
            member_notation = analysis.get("member_notation", {})
            member_types_found = sum(1 for v in member_notation.values() if v)
            
            # Check bolt notation
            bolt_notation = analysis.get("bolt_notation", {})
            has_fasteners = bolt_notation.get("has_bolt_sizes", False) or bolt_notation.get("has_weld_details", False)
            
            rows.append({
                "Drawing_name": analysis["name"],
                "Category": category.replace("_", " ").title(),
                "Date_OK": "✓" if analysis["has_date"] else "✗",
                "Dimensions_OK": "✓" if analysis["has_dimensions"] else "✗",
                "Piecemarks": analysis["total_piecemarks"],
                "Title_Block": title_block_score,
                "Title_Complete": "✓" if title_block_complete else "✗",
                "Member_Types": member_types_found,
                "Has_Fasteners": "✓" if has_fasteners else "✗",
            })
    
    df = pd.DataFrame(rows)
    return df


def generate_summary_stats(
    comparison_df: pd.DataFrame,
    status_df: pd.DataFrame,
) -> Dict:
    """
    Generate summary statistics from comparison and status reports.
    
    Args:
        comparison_df: DataFrame from compare_piecemarks
        status_df: DataFrame from build_drawing_status_report
        
    Returns:
        Dict with summary stats
    """
    # Initialize stats
    missing_in_target = 0
    total_piecemarks = comparison_df.shape[0] if not comparison_df.empty else 0
    
    # Count piecemarks missing in target (if column exists)
    if not comparison_df.empty and "Found_in_target" in comparison_df.columns:
        missing_in_target = comparison_df[~comparison_df["Found_in_target"]].shape[0]
    
    # Count drawings with missing date/dimensions
    missing_date = 0
    missing_dimensions = 0
    total_drawings = status_df.shape[0] if not status_df.empty else 0
    
    if not status_df.empty:
        missing_date = (status_df["Has_date"] == "✗").sum()
        missing_dimensions = (status_df["Has_dimensions"] == "✗").sum()
    
    return {
        "missing_in_target": missing_in_target,
        "total_piecemarks": total_piecemarks,
        "missing_date": missing_date,
        "missing_dimensions": missing_dimensions,
        "total_drawings": total_drawings,
    }
