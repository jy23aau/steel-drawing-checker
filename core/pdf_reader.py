"""
PDF to image conversion utilities.
"""

import io
from pathlib import Path
from typing import Union, List
import pdf2image
import config


def pdf_to_images(pdf_input: Union[str, Path, bytes]) -> List:
    """
    Convert a PDF file to a list of PIL Image objects.
    
    Args:
        pdf_input: Either a file path (str/Path) or bytes from an uploaded file
        
    Returns:
        List of PIL Image objects (one per page)
    """
    try:
        if isinstance(pdf_input, (str, Path)):
            # File path provided
            images = pdf2image.convert_from_path(
                pdf_input,
                dpi=config.DPI_CONVERSION,
                poppler_path=config.POPPLER_PATH if config.POPPLER_PATH else None,
            )
        else:
            # Bytes provided (e.g., from Streamlit file uploader)
            images = pdf2image.convert_from_bytes(
                pdf_input,
                dpi=config.DPI_CONVERSION,
                poppler_path=config.POPPLER_PATH if config.POPPLER_PATH else None,
            )
        return images
    except Exception as e:
        raise RuntimeError(f"Error converting PDF to images: {str(e)}") from e
