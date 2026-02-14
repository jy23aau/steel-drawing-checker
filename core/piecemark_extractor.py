"""
Piecemark extraction utilities.
"""

import re
from typing import Set, Dict, List, Tuple, Union
from pathlib import Path
import config
from core.pdf_reader import pdf_to_images
from core.ocr_utils import extract_text_from_pdf_images


def extract_piecemarks(text: str) -> Set[str]:
    """
    Extract piecemarks from text using regex pattern.
    
    Matches patterns like: B123, C12, PL10x200, B1A, B001, etc.
    
    Args:
        text: Input text from OCR
        
    Returns:
        Set of unique piecemarks found
    """
    matches = re.findall(config.PIECEMARK_PATTERN, text, re.IGNORECASE)
    # Normalize to uppercase for consistent comparison
    piecemarks = set(match.upper() for match in matches)
    return piecemarks


def extract_piecemarks_from_file(file_input: Union[str, Path, bytes]) -> Set[str]:
    """
    Extract piecemarks from a PDF file.
    
    Args:
        file_input: File path (str/Path) or bytes from uploaded file
        
    Returns:
        Set of unique piecemarks found in the PDF
    """
    try:
        # Convert PDF to images
        images = pdf_to_images(file_input)
        
        # Extract text from all pages
        text = extract_text_from_pdf_images(images)
        
        # Extract piecemarks
        piecemarks = extract_piecemarks(text)
        
        return piecemarks
    except Exception as e:
        raise RuntimeError(f"Error extracting piecemarks from file: {str(e)}") from e


def build_piecemark_index(
    files: List[Union[str, Path, bytes, Tuple[str, bytes]]],
    file_names: List[str] = None,
) -> Dict[str, List[str]]:
    """
    Build a piecemark index from multiple files.
    
    Returns a mapping: piecemark -> list of drawing names that contain it
    
    Args:
        files: List of file paths or bytes (from uploaded files)
        file_names: Corresponding file names (optional, used for display)
        
    Returns:
        Dict mapping piecemark -> list of drawing names
    """
    if file_names is None:
        file_names = [f"Drawing_{i+1}" for i in range(len(files))]
    
    index = {}
    
    for file_input, file_name in zip(files, file_names):
        try:
            piecemarks = extract_piecemarks_from_file(file_input)
            
            for piecemark in piecemarks:
                if piecemark not in index:
                    index[piecemark] = []
                index[piecemark].append(file_name)
        except Exception as e:
            # Log error but continue processing other files
            print(f"Warning: Failed to extract piecemarks from {file_name}: {str(e)}")
    
    return index


def get_all_piecemarks(index: Dict[str, List[str]]) -> Set[str]:
    """
    Get all unique piecemarks from an index.
    
    Args:
        index: Piecemark index from build_piecemark_index
        
    Returns:
        Set of all piecemarks
    """
    return set(index.keys())
