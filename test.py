#!/usr/bin/env python3
"""
Automated test for Kani TTS (no user input needed)
"""

import os
import sys
from pathlib import Path

# Fix encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

try:
    import requests
except ImportError:
    print("Missing requests. Install: pip install requests")
    sys.exit(1)


def test_api():
    """Test if HF API is accessible."""
    print("[*] Testing HuggingFace API connectivity...")
    
    hf_token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_TOKEN")
    
    if not hf_token:
        # Check if token file exists
        token_file = "hf_token.txt"
        if os.path.exists(token_file):
            with open(token_file, 'r') as f:
                hf_token = f.read().strip()
    
    if not hf_token:
        print("[!] No HF token found. Run main.py first to set it up.")
        print("    Or set: set HF_TOKEN=your_token")
        return False
    
    # Quick API test
    headers = {
        "Authorization": f"Bearer {hf_token}",
        "Accept": "audio/wav"
    }
    
    payload = {
        "inputs": "Xin chào",
        "parameters": {"speaker_id": "hung"}
    }
    
    try:
        resp = requests.post(
            "https://api-inference.huggingface.co/models/pnnbao-ump/kani-tts-370m-vie",
            headers=headers,
            json=payload,
            timeout=30
        )
        
        if resp.status_code == 200:
            print(f"[OK] API works! (received {len(resp.content)} bytes)")
            return True
        else:
            try:
                err = resp.json()
            except:
                err = resp.text
            print(f"[ERR] API error {resp.status_code}: {err}")
            return False
            
    except Exception as e:
        print(f"[ERR] Connection error: {e}")
        return False


def check_files():
    """Check if required files exist."""
    print("\n[*] Checking files...")
    
    files = {
        "main.py": "Main script",
        "requirements.txt": "Dependencies",
        "script.txt": "Input text",
    }
    
    for fname, desc in files.items():
        if os.path.exists(fname):
            size = os.path.getsize(fname)
            print(f"  [OK] {fname} ({size} bytes) - {desc}")
        else:
            print(f"  [!] Missing: {fname}")
    
    return all(os.path.exists(f) for f in files.keys())


if __name__ == '__main__':
    print("="*60)
    print("TEST: Kani TTS - System Check")
    print("="*60 + "\n")
    
    if not check_files():
        print("\n[ERR] Missing required files!")
        sys.exit(1)
    
    if not test_api():
        print("\n[!] API test failed. Check your HF token.")
        sys.exit(1)
    
    print("\n[OK] All checks passed! Ready to use main.py")
