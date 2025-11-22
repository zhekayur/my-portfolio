import os
import sys
from services import sheets_service, TelegramService

def check_file(path):
    if os.path.exists(path):
        print(f"[OK] Found {path}")
        return True
    else:
        print(f"[MISSING] Missing {path}")
        return False

def verify_setup():
    print("--- Verifying Files ---")
    required_files = [
        '.env',
        'services.py',
        'main.py',
        'static/css/style.css',
        'static/img/hero-bg.png',
        'static/img/case-study-1.png',
        'static/img/avatar-yevhen.jpg',
        'static/img/avatar-collab.png',
        'templates/home.html',
        'templates/services.html',
        'templates/base.html',
        'templates/thank_you.html',
        'templates/privacy_policy.html',
        'templates/terms_of_service.html'
    ]
    
    all_files_exist = True
    for f in required_files:
        if not check_file(f):
            all_files_exist = False
            
    if not all_files_exist:
        print("\n[FAIL] Some files are missing.")
        sys.exit(1)
        
    print("\n--- Verifying Services ---")
    # Check if services can be imported and initialized (which we did at top)
    if sheets_service:
        print("[OK] Google Sheets Service initialized")
    else:
        print("[FAIL] Google Sheets Service failed to initialize")
        
    print("\n[OK] Verification Complete. App structure is correct.")

if __name__ == "__main__":
    verify_setup()
