"""
Setup script for Hinglish Toxic Comment Detection System
"""

import os
import sys


def create_directories():
    """Create necessary directories"""
    dirs = [
        './saved_model',
        './plots'
    ]
    
    for directory in dirs:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created directory: {directory}")


def check_files():
    """Check if required files exist"""
    print("\nChecking required files...")
    
    import config
    
    files_to_check = [
        (config.FASTTEXT_PATH, "HingFT FastText embeddings"),
        (config.CSV_PATH, "Dataset CSV")
    ]
    
    all_exist = True
    
    for filepath, description in files_to_check:
        if os.path.exists(filepath):
            print(f"✓ Found: {description}")
        else:
            print(f"✗ Missing: {description}")
            print(f"  Expected at: {filepath}")
            all_exist = False
    
    return all_exist


def main():
    """Main setup function"""
    print("="*60)
    print("HINGLISH TOXIC COMMENT DETECTION - SETUP")
    print("="*60)
    
    print("\n1. Creating directories...")
    create_directories()
    
    print("\n2. Checking Python version...")
    python_version = sys.version_info
    print(f"   Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version.major != 3 or python_version.minor != 12:
        print("   ⚠ Warning: Recommended Python version is 3.12.6")
    else:
        print("   ✓ Python version OK")
    
    print("\n3. Checking dependencies...")
    try:
        import tensorflow
        import pandas
        import sklearn
        import fasttext
        print("   ✓ All dependencies installed")
    except ImportError as e:
        print(f"   ✗ Missing dependency: {e}")
        print("   Run: pip install -r requirements.txt")
        return
    
    print("\n4. Checking required files...")
    if check_files():
        print("\n✓ Setup complete! All files found.")
        print("\nNext steps:")
        print("  1. Train the model: python train.py")
        print("  2. Make predictions: python predict.py")
    else:
        print("\n✗ Setup incomplete. Please:")
        print("  1. Update file paths in config.py")
        print("  2. Ensure HingFT .bin file and dataset CSV are available")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()
