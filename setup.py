#!/usr/bin/env python3
"""
Quick setup script for Windows users
Run this after installing Python if automated setup fails
"""

import subprocess
import sys
import os

def run_command(cmd, description=""):
    """Run a shell command"""
    if description:
        print(f"\n{'='*50}")
        print(f"  {description}")
        print(f"{'='*50}\n")
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=False, text=True)
        if result.returncode != 0:
            print(f"\n❌ Command failed: {cmd}")
            return False
        return True
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("   🫀 PulseGuard AI - Quick Setup Script".center(60))
    print("="*60 + "\n")
    
    # Check Python version
    print(f"✅ Python Version: {sys.version.split()[0]}")
    
    # Create virtual environment
    if not os.path.exists('venv'):
        if not run_command(f'"{sys.executable}" -m venv venv', "Creating Virtual Environment"):
            return False
    else:
        print("\n✅ Virtual environment already exists")
    
    # Determine pip command based on OS
    pip_cmd = 'venv\\Scripts\\pip.exe' if sys.platform == 'win32' else 'venv/bin/pip'
    
    # Upgrade pip
    if not run_command(f'"{sys.executable}" -m pip install --upgrade pip', "Upgrading pip"):
        return False
    
    # Install requirements
    if not run_command(f'"{sys.executable}" -m pip install -r requirements.txt', "Installing Dependencies"):
        return False
    
    print("\n" + "="*60)
    print("✅ Installation Completed Successfully!".center(60))
    print("="*60 + "\n")
    
    print("📝 Next Steps:")
    print("-" * 60)
    
    if sys.platform == 'win32':
        print(f'\n1. Activate virtual environment:')
        print(f'   venv\\Scripts\\activate.bat')
        print(f'\n2. Run the application:')
        print(f'   python run.py')
    else:
        print(f'\n1. Activate virtual environment:')
        print(f'   source venv/bin/activate')
        print(f'\n2. Run the application:')
        print(f'   python run.py')
    
    print(f'\n3. Open browser and visit:')
    print(f'   http://localhost:5000')
    print("\n" + "="*60 + "\n")

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        sys.exit(1)
