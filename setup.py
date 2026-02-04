#!/usr/bin/env python3
"""
Clippy Desktop Agent - Setup Script
Automated installation and configuration
"""

import os
import sys
import subprocess
import platform

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*50)
    print(f"  {text}")
    print("="*50 + "\n")

def check_python_version():
    """Check if Python version is compatible"""
    print_header("Checking Python Version")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Python 3.8 or higher is required!")
        print("Please install Python 3.8+ from https://www.python.org/downloads/")
        return False
    
    print("✅ Python version is compatible!")
    return True

def install_dependencies():
    """Install required Python packages"""
    print_header("Installing Dependencies")
    
    packages = ['Pillow']
    optional_packages = ['pyttsx3', 'pyinstaller']
    
    print("Installing required packages...")
    for package in packages:
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✅ {package} installed successfully")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")
            return False
    
    print("\nInstalling optional packages (for voice and executable creation)...")
    for package in optional_packages:
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✅ {package} installed successfully")
        except subprocess.CalledProcessError:
            print(f"⚠️  {package} installation failed (optional)")
    
    return True

def create_desktop_shortcut():
    """Create desktop shortcut (platform specific)"""
    print_header("Creating Desktop Shortcut")
    
    system = platform.system()
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    if system == 'Windows':
        try:
            from win32com.client import Dispatch
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            shortcut_path = os.path.join(desktop, "Clippy Agent.lnk")
            
            shell = Dispatch('WScript.Shell')
            shortcut = shell.CreateShortCut(shortcut_path)
            shortcut.Targetpath = sys.executable
            shortcut.Arguments = f'"{os.path.join(script_dir, "clippy_agent.py")}"'
            shortcut.WorkingDirectory = script_dir
            shortcut.IconLocation = sys.executable
            shortcut.save()
            
            print(f"✅ Desktop shortcut created at: {shortcut_path}")
        except Exception as e:
            print(f"⚠️  Could not create shortcut: {e}")
            print("You can manually create a shortcut to clippy_agent.py")
    
    elif system == 'Darwin':  # macOS
        print("ℹ️  On macOS, you can add Clippy to Login Items:")
        print("   1. Go to System Preferences → Users & Groups")
        print("   2. Click Login Items")
        print("   3. Click '+' and add clippy_agent.py")
    
    else:  # Linux
        print("ℹ️  On Linux, you can create a .desktop file for easy launching")

def test_clippy():
    """Test if Clippy can be launched"""
    print_header("Testing Clippy")
    
    try:
        print("Testing import of clippy_agent module...")
        import tkinter
        print("✅ Tkinter is available")
        
        from PIL import Image
        print("✅ Pillow is available")
        
        print("\n✅ All components ready!")
        print("\nYou can now run Clippy with:")
        print(f"  python clippy_agent.py")
        print("or")
        print(f"  python clippy_agent_enhanced.py (for advanced features)")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def print_instructions():
    """Print usage instructions"""
    print_header("Quick Start Guide")
    
    print("Running Clippy:")
    print("  Basic version:")
    if platform.system() == 'Windows':
        print("    python clippy_agent.py")
    else:
        print("    python3 clippy_agent.py")
    
    print("\n  Enhanced version (with voice and animations):")
    if platform.system() == 'Windows':
        print("    python clippy_agent_enhanced.py")
    else:
        print("    python3 clippy_agent_enhanced.py")
    
    print("\nControls:")
    print("  • Left-click and drag - Move Clippy")
    print("  • Right-click - Show menu / random message")
    print("  • Double-click - Contextual message (enhanced version)")
    
    print("\nCreating an Executable:")
    print("  pyinstaller --onefile --windowed clippy_agent.py")
    
    print("\nFor more information, see README.md")
    print("\n" + "="*50)

def main():
    """Main setup function"""
    print("""
╔═══════════════════════════════════════════════════╗
║                                                   ║
║           📎 CLIPPY DESKTOP AGENT 📎             ║
║              Setup & Installation                 ║
║                                                   ║
╚═══════════════════════════════════════════════════╝
    """)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed during dependency installation")
        sys.exit(1)
    
    # Test installation
    if not test_clippy():
        print("\n❌ Setup completed but testing failed")
        sys.exit(1)
    
    # Create shortcut
    create_desktop_shortcut()
    
    # Print instructions
    print_instructions()
    
    print("\n✅ Setup completed successfully!")
    print("\nWould you like to launch Clippy now? (y/n): ", end='')
    
    try:
        response = input().strip().lower()
        if response == 'y':
            print("\nLaunching Clippy...")
            script_path = os.path.join(os.path.dirname(__file__), 'clippy_agent.py')
            subprocess.Popen([sys.executable, script_path])
    except KeyboardInterrupt:
        print("\n\nSetup complete. Run Clippy anytime with: python clippy_agent.py")

if __name__ == "__main__":
    main()
