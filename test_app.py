"""
Test script to verify the application can start
"""
import sys
import os

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 70)
print("OnlyPets Application - Startup Test")
print("=" * 70)

# Test 1: Python version
print("\n[1/6] Checking Python version...")
print(f"[OK] Python {sys.version}")

# Test 2: Required packages
print("\n[2/6] Checking required packages...")
try:
    import customtkinter as ctk
    print(f"[OK] customtkinter {ctk.__version__}")
except ImportError as e:
    print(f"[ERROR] customtkinter not found: {e}")
    sys.exit(1)

try:
    from PIL import Image
    print(f"[OK] Pillow (PIL) installed")
except ImportError as e:
    print(f"[ERROR] Pillow not found: {e}")
    sys.exit(1)

# Test 3: Data files
print("\n[3/6] Checking data files...")
data_files = ['data/pets.json', 'data/services.json', 'data/products.json', 'data/users.json']
for file in data_files:
    if os.path.exists(file):
        print(f"[OK] {file} exists")
    else:
        print(f"[MISSING] {file}")

# Test 4: Models
print("\n[4/6] Testing models...")
try:
    from models.data_manager import data_manager
    print(f"[OK] data_manager loaded")
    
    from models.app_state import app_state
    print(f"[OK] app_state loaded")
    print(f"  - Pets: {len(app_state.pets)}")
    print(f"  - Services: {len(app_state.services)}")
    
    from models.types import Pet, Service, Product, User
    print(f"[OK] types loaded")
except Exception as e:
    print(f"[ERROR] Error loading models: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 5: Views
print("\n[5/6] Testing views...")
try:
    from views.admin_page import AdminPage
    print(f"[OK] admin_page loaded")
    
    from views.header import Header
    print(f"[OK] header loaded")
    
    from views.home_page import HomePage
    print(f"[OK] home_page loaded")
except Exception as e:
    print(f"[ERROR] Error loading views: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 6: Main application
print("\n[6/6] Testing main application...")
try:
    import main
    print(f"[OK] main module loaded")
except Exception as e:
    print(f"[ERROR] Error loading main: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 70)
print("[SUCCESS] ALL TESTS PASSED - Application is ready to run!")
print("=" * 70)
print("\nTo start the application, run:")
print("  python main.py")
print("\nDefault admin credentials:")
from config.admin_config import AdminConfig
AdminConfig.print_credentials()
print("=" * 70)
