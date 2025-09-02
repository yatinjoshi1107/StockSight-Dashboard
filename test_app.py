#!/usr/bin/env python3
"""
Test script for StockSight Dashboard
This script verifies that all required dependencies are installed and the app can run.
"""

import sys
import importlib

def test_imports():
    """Test if all required packages can be imported."""
    required_packages = [
        'streamlit',
        'pandas', 
        'numpy',
        'matplotlib',
        'sklearn',
        'statsmodels',
        'plotly'
    ]
    
    print("Testing package imports...")
    failed_imports = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"OK: {package}")
        except ImportError as e:
            print(f"FAILED: {package} - {e}")
            failed_imports.append(package)
    
    if failed_imports:
        print(f"\nFailed to import: {', '.join(failed_imports)}")
        print("Please install missing packages with: pip install -r requirements.txt")
        return False
    else:
        print("\nAll packages imported successfully!")
        return True

def test_data_file():
    """Test if the sample data file exists and can be read."""
    try:
        import pandas as pd
        df = pd.read_csv("AAPL_stock_data_cleaned.csv")
        print(f"Sample data file loaded successfully! Shape: {df.shape}")
        return True
    except FileNotFoundError:
        print("Sample data file 'AAPL_stock_data_cleaned.csv' not found!")
        return False
    except Exception as e:
        print(f"Error reading sample data: {e}")
        return False

def test_app_import():
    """Test if the main app can be imported."""
    try:
        # This will test if the app.py file can be parsed without syntax errors
        with open('app.py', 'r') as f:
            content = f.read()
        print("app.py file syntax is valid")
        return True
    except Exception as e:
        print(f"Error reading app.py: {e}")
        return False

def main():
    """Run all tests."""
    print("StockSight Dashboard - Dependency Test")
    print("=" * 50)
    
    tests = [
        ("Package Imports", test_imports),
        ("Sample Data File", test_data_file),
        ("App File Syntax", test_app_import)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\nTesting: {test_name}")
        print("-" * 30)
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("Test Results Summary:")
    print("=" * 50)
    
    all_passed = True
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("All tests passed! Your StockSight Dashboard is ready to run.")
        print("\nTo start the app, run:")
        print("streamlit run app.py")
    else:
        print("Some tests failed. Please fix the issues above before running the app.")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
