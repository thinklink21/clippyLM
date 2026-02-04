# 📎 Clippy Desktop Agent - Quick Reference Card

---

## 🚀 Quick Start

### Windows
```cmd
cd clippy-agent
python clippy_agent.py
```

### macOS/Linux
```bash
cd clippy-agent
python3 clippy_agent.py
```

---

## ⌨️ Keyboard & Mouse Controls

| Action | Basic Version | Enhanced Version |
|--------|--------------|------------------|
| **Move Clippy** | Left-click + drag | Left-click + drag |
| **Show message** | Right-click | Double-click |
| **Open menu** | - | Right-click |
| **Exit** | Close terminal | Right-click → Exit |

---

## 🎮 Enhanced Version Menu

- **Say Hello** - Voice greeting
- **Bounce** - Bounce animation
- **Wave** - Wave animation  
- **Toggle Voice** - Enable/disable speech
- **Exit** - Close Clippy

---

## 🎨 Quick Customization

### Change Color
Find: `clippy_color = '#C0C0C0'`
Change to: `'#FFD700'` (gold), `'#FF6347'` (red), `'#4169E1'` (blue)

### Change Size
Find: `eye_size = 20`
Change to: `30` (bigger) or `15` (smaller)

### Message Frequency
Find: `if random.random() < 0.002:`
Change to: `0.001` (less) or `0.005` (more)

### Window Size
```python
self.window_width = 250   # Change this
self.window_height = 300  # Change this
```

### Starting Position
```python
.geometry("250x300+100+100")  # +X+Y from top-left
```

---

## 📦 Create Executable

### One-time Setup
```bash
pip install pyinstaller
```

### Build
```bash
pyinstaller --onefile --windowed clippy_agent.py
```

### Find It
- Windows: `dist\clippy_agent.exe`
- macOS: `dist/clippy_agent`

---

## 🔧 Common Issues

| Problem | Solution |
|---------|----------|
| "Python not recognized" | Reinstall Python with "Add to PATH" checked |
| "No module 'tkinter'" | Reinstall Python with tcl/tk option |
| "No module 'PIL'" | `pip install Pillow` |
| No transparency | Normal on some systems |
| High CPU usage | Change `after(16, ...)` to `after(33, ...)` |
| Voice doesn't work | `pip install pyttsx3` |

---

## 📝 Adding Custom Messages

```python
self.messages = [
    "Your message\nhere!",
    "Line 2\nLine 3",
    "Add more!",
]
```

---

## 🎯 File Structure

```
clippy-agent/
├── clippy_agent.py           # Basic version
├── clippy_agent_enhanced.py  # Advanced version
├── requirements.txt          # Dependencies
├── setup.py                  # Auto installer
├── README.md                 # Documentation
└── TUTORIAL.md               # Step-by-step guide
```

---

## 🔢 Version Comparison

| Feature | Basic | Enhanced |
|---------|-------|----------|
| Googly eyes | ✅ | ✅ |
| Eye tracking | ✅ | ✅ |
| Random messages | ✅ | ✅ |
| Draggable | ✅ | ✅ |
| Bounce animation | ❌ | ✅ |
| Wave animation | ❌ | ✅ |
| Voice/TTS | ❌ | ✅ |
| Context menu | ❌ | ✅ |
| Time-based messages | ❌ | ✅ |

---

## 🎨 Color Codes (Hex)

| Color | Code |
|-------|------|
| Silver (default) | `#C0C0C0` |
| Gold | `#FFD700` |
| Tomato Red | `#FF6347` |
| Royal Blue | `#4169E1` |
| Lime Green | `#32CD32` |
| Hot Pink | `#FF69B4` |
| Purple | `#9370DB` |
| Orange | `#FFA500` |

---

## 🌟 Tips

1. **Run on startup**: Add to Startup folder (Windows) or Login Items (macOS)
2. **Multiple Clippys**: Run the script multiple times
3. **Lower CPU**: Reduce FPS from 60 to 30
4. **Bigger eyes**: Increase `eye_size` value
5. **More messages**: Add to `self.messages` list
6. **Custom position**: Change geometry coordinates

---

## 📱 Dependencies

**Required:**
- Python 3.8+
- Pillow (pip install Pillow)

**Optional:**
- pyttsx3 (voice)
- pyinstaller (exe creation)

---

## 🆘 Help Commands

### Check Python
```bash
python --version
```

### Check Dependencies
```bash
pip list
```

### Install Everything
```bash
pip install -r requirements.txt
```

### Verbose Run (debug)
```bash
python -v clippy_agent.py
```

---

**💡 Pro Tip:** Keep this card handy for quick reference!

**🌐 More Info:** Check README.md and TUTORIAL.md

---

Made with ❤️ and nostalgia 📎
