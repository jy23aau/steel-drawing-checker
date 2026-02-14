"""
Test script to validate Steel Drawing Checker setup.

Run this to verify all dependencies are installed correctly:
    python test_setup.py
"""

import sys
import importlib
from pathlib import Path


def test_import(module_name: str, package_name: str = None) -> bool:
    """Test if a module can be imported."""
    if package_name is None:
        package_name = module_name
    
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name}: OK")
        return True
    except ImportError as e:
        print(f"❌ {package_name}: FAILED - {str(e)}")
        return False


def test_config_paths() -> bool:
    """Test if configured paths exist."""
    try:
        import config
        
        print("\n--- Checking Configuration Paths ---")
        
        # Check Tesseract path
        tesseract_ok = False
        if config.TESSERACT_PATH:
            from pathlib import Path as PathlibPath
            if PathlibPath(config.TESSERACT_PATH).exists():
                print(f"✅ Tesseract: {config.TESSERACT_PATH}")
                tesseract_ok = True
            else:
                print(f"⚠️  Tesseract path not found: {config.TESSERACT_PATH}")
        else:
            print("⚠️  Tesseract path not configured")
        
        # Check Poppler path
        poppler_ok = False
        if config.POPPLER_PATH:
            from pathlib import Path as PathlibPath
            if PathlibPath(config.POPPLER_PATH).exists():
                print(f"✅ Poppler: {config.POPPLER_PATH}")
                poppler_ok = True
            else:
                print(f"⚠️  Poppler path not found: {config.POPPLER_PATH}")
        else:
            print("⚠️  Poppler path not configured or in system PATH")
        
        return tesseract_ok  # Tesseract is more critical
        
    except Exception as e:
        print(f"❌ Error checking paths: {str(e)}")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("Steel Drawing Checker - Setup Validation")
    print("=" * 60)
    
    print("\n--- Checking Python Dependencies ---")
    
    dependencies = [
        ("streamlit", "Streamlit"),
        ("pandas", "Pandas"),
        ("pdf2image", "pdf2image"),
        ("pytesseract", "pytesseract"),
        ("cv2", "OpenCV"),
        ("PIL", "Pillow"),
        ("openpyxl", "openpyxl"),
        ("numpy", "NumPy"),
    ]
    
    all_ok = True
    for module, name in dependencies:
        if not test_import(module, name):
            all_ok = False
    
    # Check config paths
    if not test_config_paths():
        all_ok = False
        print("\n⚠️  Note: Tesseract and/or Poppler paths need to be configured.")
        print("   Edit config.py and set the correct paths for your system.")
    
    print("\n" + "=" * 60)
    if all_ok:
        print("✅ All checks passed! You can now run:")
        print("   streamlit run app.py")
    else:
        print("❌ Some checks failed. Please resolve issues above.")
        print("\nQuick fixes:")
        print("  1. Run: pip install -r requirements.txt")
        print("  2. Install Tesseract and Poppler (see README.md)")
        print("  3. Update paths in config.py")
    print("=" * 60)
    
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
