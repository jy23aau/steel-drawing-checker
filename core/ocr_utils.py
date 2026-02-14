"""
OCR utilities for extracting text from images.
"""

import cv2
import numpy as np
import pytesseract
from PIL import Image
from typing import Union, List
import config


# Configure Tesseract path
if config.TESSERACT_PATH:
    pytesseract.pytesseract.pytesseract_cmd = config.TESSERACT_PATH


def image_to_text(image: Image.Image) -> str:
    """
    Convert a PIL Image to text using OCR.
    
    Applies preprocessing:
    - Convert to grayscale
    - Apply Otsu threshold
    - Extract text with Tesseract
    
    Args:
        image: PIL Image object
        
    Returns:
        Extracted text (cleaned)
    """
    try:
        # Convert PIL image to numpy array
        img_array = np.array(image)
        
        # Convert to grayscale if needed
        if len(img_array.shape) == 3:
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        else:
            gray = img_array
        
        # Apply Otsu's thresholding for better OCR accuracy
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Extract text using Tesseract
        text = pytesseract.image_to_string(thresh, lang=config.LANGUAGE)
        
        # Clean up text
        text = clean_text(text)
        
        return text
    except Exception as e:
        raise RuntimeError(f"Error extracting text from image: {str(e)}") from e


def clean_text(text: str) -> str:
    """
    Clean extracted OCR text.
    
    - Removes extra whitespace
    - Normalizes line endings
    - Strips leading/trailing spaces
    
    Args:
        text: Raw OCR text
        
    Returns:
        Cleaned text
    """
    # Normalize whitespace
    lines = text.split('\n')
    lines = [line.strip() for line in lines if line.strip()]
    text = '\n'.join(lines)
    
    # Replace multiple spaces with single space
    text = ' '.join(text.split())
    
    return text


def extract_text_from_pdf_images(images: List[Image.Image]) -> str:
    """
    Extract text from a list of PDF page images.
    
    Args:
        images: List of PIL Image objects
        
    Returns:
        Combined text from all pages
    """
    all_text = []
    
    for page_num, image in enumerate(images, 1):
        try:
            text = image_to_text(image)
            all_text.append(f"--- PAGE {page_num} ---\n{text}")
        except Exception as e:
            # Log error but continue processing other pages
            all_text.append(f"--- PAGE {page_num} (ERROR) ---\nFailed to extract: {str(e)}")
    
    return '\n\n'.join(all_text)
