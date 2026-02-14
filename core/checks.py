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
    Check if text contains a date in the title block.
    
    Looks for:
    - "DATE" keyword (case-insensitive)
    - Date pattern (dd/mm/yyyy, dd-mm-yyyy)
    
    Args:
        text: Extracted OCR text
        
    Returns:
        True if date found, False otherwise
    """
    # Check for DATE keyword
    if re.search(r'\bDATE\b', text, re.IGNORECASE):
        return True
    
    # Check for date pattern (dd/mm/yyyy or dd-mm-yyyy)
    if re.search(r'\d{1,2}[/-]\d{1,2}[/-]\d{4}', text):
        return True
    
    return False


def check_has_dimensions(text: str) -> bool:
    """
    Check if text contains dimension information.
    
    Looks for patterns like:
    - "100mm", "50 mm"
    - "100x200"
    - "Ø50" (diameter notation)
    
    Args:
        text: Extracted OCR text
        
    Returns:
        True if dimensions found, False otherwise
    """
    # Check for dimension patterns: "XXmm" or "XX mm"
    if re.search(r'\d{2,4}\s*mm', text, re.IGNORECASE):
        return True
    
    # Check for "X x Y" pattern (e.g., "100x200")
    if re.search(r'\d+\s*[xX]\s*\d+', text):
        return True
    
    # Check for diameter notation (e.g., "Ø50")
    if re.search(r'[ØØ]\s*\d+', text):
        return True
    
    return False


def analyze_drawing_file(
    file_input,
    file_name: str,
) -> Dict:
    """
    Analyze a single drawing file for piecemarks, date, and dimensions.
    
    Args:
        file_input: File path or bytes from uploaded file
        file_name: Name of the drawing
        
    Returns:
        Dict with keys: name, piecemarks, has_date, has_dimensions, total_piecemarks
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
        
        return {
            "name": file_name,
            "piecemarks": piecemarks,
            "has_date": has_date,
            "has_dimensions": has_dimensions,
            "total_piecemarks": len(piecemarks),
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
    Build a report of drawing status (date, dimensions, piecemarks).
    
    Args:
        analyses: Dict mapping category -> list of analysis dicts
        
    Returns:
        DataFrame with drawing status info
    """
    rows = []
    
    for category, analysis_list in analyses.items():
        for analysis in analysis_list:
            rows.append({
                "Drawing_name": analysis["name"],
                "Category": category.replace("_", " ").title(),
                "Has_date": "✓" if analysis["has_date"] else "✗",
                "Has_dimensions": "✓" if analysis["has_dimensions"] else "✗",
                "Total_piecemarks": analysis["total_piecemarks"],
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
