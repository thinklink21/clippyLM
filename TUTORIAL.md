# 📎 Clippy Desktop Agent - Step-by-Step Tutorial

## Complete Installation Guide

This tutorial will walk you through every step of installing and running your Clippy desktop companion.

---

## Part 1: Setting Up Python (Beginners)

### Windows Users

#### Step 1: Download Python
1. Open your web browser
2. Go to https://www.python.org/downloads/
3. Click the yellow "Download Python 3.x.x" button
4. Save the installer to your Downloads folder

#### Step 2: Install Python
1. Find the downloaded file (usually in Downloads folder)
2. Double-click the installer
3. **IMPORTANT**: Check the box "Add Python to PATH" at the bottom
4. Click "Install Now"
5. Wait for installation to complete
6. Click "Close"

#### Step 3: Verify Installation
1. Press `Win + R` on your keyboard
2. Type `cmd` and press Enter
3. In the black window, type: `python --version`
4. You should see something like "Python 3.12.0"
5. If you see an error, Python wasn't installed correctly - try reinstalling

### macOS Users

#### Step 1: Install Homebrew (if not already installed)
1. Open Terminal (press `Cmd + Space`, type "Terminal", press Enter)
2. Copy and paste this command:
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
3. Press Enter and follow the prompts
4. Enter your password when asked

#### Step 2: Install Python
1. In Terminal, type:
   ```bash
   brew install python3
   ```
2. Press Enter and wait for installation

#### Step 3: Verify Installation
1. In Terminal, type: `python3 --version`
2. You should see something like "Python 3.12.0"

---

## Part 2: Getting Clippy Files

### Option A: Download Files Individually

1. Create a new folder on your Desktop called "clippy-agent"
2. Save each of these files to that folder:
   - `clippy_agent.py` (main program)
   - `clippy_agent_enhanced.py` (advanced version)
   - `requirements.txt` (dependencies list)
   - `setup.py` (automated installer)
   - `README.md` (documentation)

### Option B: Use Git (Advanced Users)

```bash
cd ~/Desktop
git clone [repository-url]
cd clippy-agent
```

---

## Part 3: Installing Dependencies

### Automated Installation (Recommended)

#### Windows
1. Open File Explorer
2. Navigate to your clippy-agent folder
3. Hold Shift and right-click in the folder
4. Select "Open PowerShell window here" or "Open Command Prompt here"
5. Type: `python setup.py`
6. Press Enter
7. Follow the prompts

#### macOS
1. Open Terminal
2. Type: `cd ~/Desktop/clippy-agent`
3. Press Enter
4. Type: `python3 setup.py`
5. Press Enter
6. Follow the prompts

### Manual Installation

#### Windows
```cmd
cd C:\Users\YourName\Desktop\clippy-agent
pip install -r requirements.txt
```

#### macOS/Linux
```bash
cd ~/Desktop/clippy-agent
pip3 install -r requirements.txt
```

---

## Part 4: Running Clippy

### First Launch - Basic Version

#### Windows
1. Open Command Prompt in the clippy-agent folder
2. Type: `python clippy_agent.py`
3. Press Enter
4. Clippy should appear on your screen!

#### macOS
1. Open Terminal
2. Type: `cd ~/Desktop/clippy-agent`
3. Type: `python3 clippy_agent.py`
4. Press Enter
5. Clippy should appear!

### First Launch - Enhanced Version (with voice and animations)

#### Windows
```cmd
python clippy_agent_enhanced.py
```

#### macOS
```bash
python3 clippy_agent_enhanced.py
```

---

## Part 5: Using Clippy

### Basic Controls

**Moving Clippy:**
1. Click and hold the left mouse button on Clippy
2. Drag to move him around your screen
3. Release to drop him in place

**Getting Messages:**
- Basic version: Right-click on Clippy
- Enhanced version: Double-click on Clippy

**Context Menu (Enhanced Version):**
1. Right-click on Clippy
2. Select from menu:
   - "Say Hello" - Clippy speaks (if voice enabled)
   - "Bounce" - Clippy bounces
   - "Wave" - Clippy waves
   - "Toggle Voice" - Turn voice on/off
   - "Exit" - Close Clippy

### Closing Clippy

**Method 1:**
- Right-click → Exit (enhanced version)
- Or close the terminal window

**Method 2:**
- Press `Ctrl + C` in the terminal window

---

## Part 6: Customization

### Changing Messages

1. Open `clippy_agent.py` in a text editor (Notepad on Windows, TextEdit on Mac)
2. Find the line that starts with `self.messages = [`
3. Add your own messages:
   ```python
   self.messages = [
       "Your custom\nmessage here!",
       "Another message!",
       "Keep adding more!",
   ]
   ```
4. Save the file
5. Run Clippy again to see your changes

### Changing Clippy's Color

1. Open `clippy_agent.py` in a text editor
2. Find this line: `clippy_color = '#C0C0C0'`
3. Change the color code:
   - `'#FFD700'` for gold
   - `'#FF6347'` for tomato red
   - `'#4169E1'` for royal blue
   - `'#32CD32'` for lime green
4. Save and run

### Changing Eye Size

1. Find: `eye_size = 20`
2. Change to a larger or smaller number
3. Save and run

### Adjusting Message Frequency

1. Find: `if random.random() < 0.002:`
2. Change 0.002 to:
   - `0.001` - less frequent
   - `0.005` - more frequent
3. Save and run

---

## Part 7: Creating an Executable (Advanced)

This lets you run Clippy without opening Terminal/Command Prompt.

### Windows

1. Open Command Prompt in clippy-agent folder
2. Type: `pip install pyinstaller`
3. Press Enter and wait
4. Type: `pyinstaller --onefile --windowed clippy_agent.py`
5. Press Enter and wait (this may take a few minutes)
6. Find the executable in: `clippy-agent\dist\clippy_agent.exe`
7. Double-click to run!

### macOS

1. Open Terminal in clippy-agent folder
2. Type: `pip3 install pyinstaller`
3. Type: `pyinstaller --onefile --windowed clippy_agent.py`
4. Find the app in: `clippy-agent/dist/`
5. Double-click to run!

---

## Part 8: Running on Startup

### Windows

1. Press `Win + R`
2. Type: `shell:startup`
3. Press Enter
4. Copy your `clippy_agent.exe` file (from dist folder) here
5. Clippy will now start when Windows starts!

**Or create a shortcut:**
1. Right-click `clippy_agent.exe`
2. Select "Create shortcut"
3. Move shortcut to Startup folder

### macOS

1. Open System Preferences
2. Go to Users & Groups
3. Select your user account
4. Click "Login Items"
5. Click the "+" button
6. Navigate to your Clippy application
7. Click "Add"

---

## Part 9: Troubleshooting

### Problem: "Python is not recognized"
**Solution:**
- Windows: Reinstall Python, make sure to check "Add to PATH"
- macOS: Use `python3` instead of `python`

### Problem: "No module named 'tkinter'"
**Solution:**
- Windows: Reinstall Python, ensure "tcl/tk" is selected
- macOS: Tkinter comes with Python, try `brew reinstall python`
- Linux: `sudo apt-get install python3-tk`

### Problem: "No module named 'PIL'"
**Solution:**
```bash
pip install Pillow
```
or
```bash
pip3 install Pillow
```

### Problem: Clippy appears but no transparency
**Solution:**
- This is normal on some systems
- The gray background is part of the transparency method
- Try the enhanced version with `-alpha` transparency

### Problem: Eyes don't follow mouse
**Solution:**
- Make sure Clippy window is not minimized
- Try moving your mouse closer to Clippy
- Check that your mouse is moving

### Problem: Voice doesn't work
**Solution:**
```bash
pip install pyttsx3
```
- On macOS, voice should work automatically
- On Windows, ensure you have audio drivers

---

## Part 10: Tips & Tricks

### Performance Optimization

If Clippy is using too much CPU:

1. Open `clippy_agent.py`
2. Find: `self.root.after(16, self.animate)`
3. Change to: `self.root.after(33, self.animate)` (30 FPS instead of 60)

### Making Clippy Smaller/Larger

1. Find these lines:
   ```python
   self.window_width = 250
   self.window_height = 300
   ```
2. Change to smaller numbers (e.g., 200, 240) or larger (e.g., 300, 360)

### Multiple Clippys

You can run multiple instances:
- Windows: Run `clippy_agent.exe` multiple times
- Terminal: Open multiple terminal windows and run the script in each

### Different Starting Position

1. Find: `self.root.geometry(f"{self.window_width}x{self.window_height}+100+100")`
2. The `+100+100` means 100 pixels from left, 100 from top
3. Change to `+500+200` or any position you like

---

## Part 11: Advanced Features

### Adding System Notifications

Install notification library:
```bash
pip install plyer
```

Add to code:
```python
from plyer import notification

notification.notify(
    title='Clippy Says',
    message='Remember to take a break!',
    timeout=10
)
```

### Detecting Active Window (Windows)

```python
import win32gui
active_window = win32gui.GetWindowText(win32gui.GetForegroundWindow())
```

### Adding More Animations

Ideas to implement:
- Jump animation
- Spin animation
- Heart emoji appearing
- Confetti effect

---

## Resources

- Python Documentation: https://docs.python.org/3/
- Tkinter Tutorial: https://docs.python.org/3/library/tkinter.html
- Pillow Documentation: https://pillow.readthedocs.io/
- PyInstaller Manual: https://pyinstaller.org/

---

## Getting Help

If you encounter issues:
1. Check the Troubleshooting section above
2. Make sure all dependencies are installed
3. Verify Python version is 3.8+
4. Try running with `python -v` for verbose output

---

**Congratulations!** You now have your own Clippy desktop agent! 📎✨

Enjoy your nostalgic companion!
