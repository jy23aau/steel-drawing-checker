"""
File utilities for handling uploads and temporary storage.
"""

import io
import os
import tempfile
from pathlib import Path
from typing import List, Union, Tuple
import config


def ensure_temp_dir():
    """Create temporary directory if it doesn't exist."""
    os.makedirs(config.TEMP_DIR, exist_ok=True)


def save_uploaded_file(uploaded_file) -> bytes:
    """
    Read uploaded file into memory as bytes.
    
    Args:
        uploaded_file: Streamlit UploadedFile object
        
    Returns:
        File contents as bytes
    """
    return uploaded_file.read()


def get_filename_from_upload(uploaded_file) -> str:
    """
    Extract filename from Streamlit UploadedFile.
    
    Args:
        uploaded_file: Streamlit UploadedFile object
        
    Returns:
        Filename string (without path)
    """
    return uploaded_file.name


def extract_file_pairs(uploaded_files: List) -> Tuple[List[bytes], List[str]]:
    """
    Extract file contents and names from list of uploaded files.
    
    Args:
        uploaded_files: List of Streamlit UploadedFile objects
        
    Returns:
        Tuple of (file_bytes_list, file_names_list)
    """
    file_bytes = []
    file_names = []
    
    for uploaded_file in uploaded_files:
        file_bytes.append(save_uploaded_file(uploaded_file))
        file_names.append(get_filename_from_upload(uploaded_file))
    
    return file_bytes, file_names


def validate_pdf_uploads(uploaded_files: List) -> Tuple[bool, str]:
    """
    Validate that uploaded files are PDFs.
    
    Args:
        uploaded_files: List of Streamlit UploadedFile objects
        
    Returns:
        Tuple of (is_valid, message)
    """
    if not uploaded_files:
        return True, ""  # Empty is valid
    
    for uploaded_file in uploaded_files:
        if not uploaded_file.name.lower().endswith('.pdf'):
            return False, f"File '{uploaded_file.name}' is not a PDF"
    
    return True, ""


def format_file_list(file_names: List[str]) -> str:
    """
    Format list of file names for display.
    
    Args:
        file_names: List of filenames
        
    Returns:
        Formatted string
    """
    if not file_names:
        return "None"
    
    return "\n".join([f"  • {name}" for name in file_names])
