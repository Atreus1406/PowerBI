#!/usr/bin/env python3
"""
Quick Start Script for Personal PowerBI Dashboard
This script checks dependencies and launches the dashboard
"""

import sys
import subprocess
import os

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit',
        'pandas',
        'plotly',
        'pymongo',
        'numpy',
        'openpyxl'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is NOT installed")
            missing_packages.append(package)
    
    return missing_packages

def install_dependencies():
    """Install missing dependencies"""
    print("\n📦 Installing dependencies from requirements.txt...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def launch_dashboard():
    """Launch the Streamlit dashboard"""
    print("\n🚀 Launching Personal PowerBI Dashboard...")
    print("Dashboard will open in your default browser")
    print("Press Ctrl+C to stop the server\n")
    
    try:
        subprocess.run(["streamlit", "run", "personal_powerbi.py"])
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped")
    except FileNotFoundError:
        print("❌ Error: streamlit command not found")
        print("Try running: pip install streamlit")

def main():
    """Main function"""
    print("=" * 60)
    print("Personal PowerBI Dashboard - Quick Start")
    print("=" * 60)
    print()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("Checking Dependencies")
    print("=" * 60)
    
    # Check dependencies
    missing = check_dependencies()
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        response = input("\nWould you like to install them now? (y/n): ")
        
        if response.lower() == 'y':
            if not install_dependencies():
                sys.exit(1)
        else:
            print("\n💡 Please install dependencies manually:")
            print("   pip install -r requirements.txt")
            sys.exit(1)
    
    print("\n" + "=" * 60)
    print("All checks passed!")
    print("=" * 60)
    
    # Launch dashboard
    input("\nPress Enter to launch the dashboard...")
    launch_dashboard()

if __name__ == "__main__":
    main()
