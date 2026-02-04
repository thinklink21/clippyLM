# 📎 Clippy Desktop Agent

A nostalgic desktop companion inspired by Microsoft's Clippy, now with AI-powered responses, voice recognition, and text-to-speech capabilities!

![Clippy Animation](https://img.shields.io/badge/Status-Active-success)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS-blue)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![AI-Powered](https://img.shields.io/badge/AI-Llama%203.1-brightgreen)

## Features

✨ **Animated Googly Eyes** - Eyes follow your mouse cursor around the screen
🤖 **AI-Powered Responses** - Uses local Llama 3.1 LLM for intelligent conversations
🎤 **Voice Recognition** - Offline speech-to-text using PocketSphinx
🔊 **Text-to-Speech** - Clippy speaks responses using pyttsx3
📎 **Classic Paperclip Design** - Faithful recreation of the beloved assistant
💬 **Dynamic Messages** - Context-aware responses powered by LLM
🎯 **Always on Top** - Stays visible while you work
🖱️ **Draggable** - Click and drag to reposition anywhere on your screen
⚡ **Completely Offline** - Works without internet connection
🌈 **Cross-Platform** - Works on both Windows and macOS

## Quick Start

### Prerequisites

- Python 3.11+
- Ollama (for running Llama models locally)
- macOS/Windows with microphone support

### Installation Steps

#### macOS Setup

1. **Install Ollama**
   ```bash
   # Download from https://ollama.ai or use Homebrew
   brew install ollama
   
   # Start Ollama server
   ollama serve
   # (keep this terminal open)
   ```

2. **Clone or download Clippy**
   ```bash
   cd ~/Desktop
   git clone <repository-url>
   cd clippy
   ```

3. **Install Python Dependencies**
   ```bash
   pip3 install -r requirements.txt
   ```

4. **Run Clippy**
   ```bash
   python3 clippy_agent_enhanced.py
   ```

#### Windows Setup

1. **Install Ollama**
   - Download from [ollama.ai](https://ollama.ai)
   - Run the installer
   - Open Command Prompt and start the server:
   ```cmd
   ollama serve
   # (keep this open)
   ```

2. **Clone or download Clippy**
   ```cmd
   cd %USERPROFILE%\Desktop
   git clone <repository-url>
   cd clippy
   ```

3. **Install Python Dependencies**
   ```cmd
   pip install -r requirements.txt
   ```

4. **Run Clippy**
   ```cmd
   python clippy_agent_enhanced.py
   ```

## Usage

### Controls

- **Left-click** - Make Clippy listen (activates microphone for 10 seconds)
- **Command+Left-click** (macOS) or **Ctrl+Left-click** (Windows) - Ask Clippy a question via text dialog
- **Right-click and drag** - Move Clippy around the screen
- **Close window** - Exit the application

### What Clippy Can Do

- Listen to voice commands and respond with AI-generated answers
- Answer questions typed in the dialog box
- Provide context-aware responses based on your input
- Speak responses aloud
- Display animated reactions and emotions

## Configuration

### Changing the LLM Model

The default model is **Llama 3.1**, but you can use any model available in Ollama.

#### Step 1: Check Available Models

```bash
# List all installed models
ollama list
```

#### Step 2: Pull a Different Model

```bash
# Pull a lightweight model (faster on CPU)
ollama pull mistral
# or
ollama pull neural-chat
# or
ollama pull dolphin-mixtral

# Pull the default model explicitly
ollama pull llama3.1
```

Popular models:
- `llama3.1` - 8B parameters (balanced, recommended)
- `mistral` - 7B parameters (fast, good quality)
- `neural-chat` - 7B parameters (optimized for chat)
- `dolphin-mixtral` - Mixture of experts (high quality)
- `llama2` - Older, smaller (legacy)

#### Step 3: Update llm_integration.py

Open `llm_integration.py` and modify the default model:

```python
class ClippyLLM:
    def __init__(self, model: str = "llama3.1", timeout: int = 30):
        # Change "llama3.1" to your desired model
        self.model = model
```

Example - switching to Mistral:
```python
def __init__(self, model: str = "mistral", timeout: int = 30):
```

#### Step 4: Restart Clippy

```bash
python3 clippy_agent_enhanced.py
```

### Fine-Tuning LLM Behavior

In `llm_integration.py`, modify the system prompt:

```python
system_prompt = """You are Clippy, a helpful and friendly AI assistant. 
You should respond briefly (1-2 sentences), helpfully, and with personality.
Keep responses concise and suitable for display in a small message bubble.
Use emojis occasionally to add personality."""
```

Customize this to change Clippy's tone and behavior.

### Adjusting Temperature and Parameters

In `llm_integration.py`, modify the API call:

```python
response = requests.post(
    f"{self.base_url}/generate",
    json={
        "model": self.model,
        "prompt": prompt,
        "stream": False,
        "temperature": 0.7,  # Lower = more deterministic, Higher = more creative
    },
    timeout=self.timeout
)
```

- `temperature`: 0.0-1.0 (lower = more focused, higher = more varied)
- Recommended: 0.5-0.8 for balanced responses

## File Structure

```
clippy/
├── clippy_agent_enhanced.py    # Main enhanced application with voice & AI
├── clippy_agent.py             # Original basic version
├── llm_integration.py          # LLM interface for Ollama
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Dependencies

### Core Dependencies

- **tkinter** - GUI framework (built-in with Python)
- **pyttsx3** - Text-to-speech
- **SpeechRecognition** - Audio processing
- **PyAudio** - Microphone access
- **pocketsphinx** - Offline speech recognition
- **requests** - HTTP library for LLM API
- **speech_recognition** - Voice recognition

All are listed in `requirements.txt`

## Customization

### Adding Your Own Messages

Edit the `messages` dictionary in `clippy_agent_enhanced.py`:

```python
self.messages = {
    'general': [
        "Your custom message here!",
        "Add as many as\nyou want!",
    ],
}
```

### Changing Clippy's Appearance

Modify these in the `draw_clippy()` method:
- `clippy_color` - Paperclip color (default: '#C0C0C0')
- `eye_size` - Eye size (default: 20)
- `pupil_size` - Pupil size (default: 8)

### Adjusting Message Frequency

In the `auto_message()` method:
```python
if random.random() < 0.001:  # Lower = less frequent, Higher = more frequent
```

### Window Size and Position

Modify in `__init__`:
```python
self.window_width = 250   # Width in pixels
self.window_height = 300  # Height in pixels
self.root.geometry(f"{self.window_width}x{self.window_height}+100+100")
```

## Troubleshooting

### "LLM not available" / Connection error

**Issue**: Clippy says LLM is not available
**Solution**:
1. Make sure Ollama server is running: `ollama serve`
2. Check that Ollama is accessible: `curl http://localhost:11434/api/tags`
3. Verify the model is installed: `ollama list`

### "Microphone not available"

**Issue**: Speech recognition doesn't work
**Solution**:
1. Check microphone permissions in System Preferences (macOS)
2. Test microphone: `python -c "import pyaudio; print('PyAudio OK')"`
3. Reinstall PyAudio: `pip install --force-reinstall pyaudio`

### Speech recognition says "no internet"

**Issue**: PocketSphinx failed and Google fallback needs internet
**Solution**:
1. Make sure pocketsphinx is installed: `pip install pocketsphinx`
2. Speak clearly and slower
3. Reduce background noise
4. Or use Command+Click to type instead of speaking

### Performance issues / High CPU usage

**Solution**:
1. Use a smaller model: `ollama pull mistral`
2. Increase timeout in llm_integration.py
3. Reduce animation FPS: change `self.root.after(16, self.animate)` to `33`

## Advanced Configuration

### Using a Different LLM Provider

To use a different LLM service, modify `llm_integration.py`:

```python
# Example: Using OpenAI instead of local Ollama
def get_response(self, user_input: str, context: str = "") -> Optional[str]:
    # Replace Ollama call with OpenAI API call
    # import openai
    # openai.api_key = "your-key"
    # response = openai.ChatCompletion.create(...)
    pass
```

### Running Headless

To run Clippy without the GUI (for testing):

```python
# In clippy_agent_enhanced.py
# Comment out: app.run()
# Instead, just test LLM:
from llm_integration import get_clippy_response
response = get_clippy_response("Hello")
print(response)
```

## Performance Notes

- **First run**: Ollama will download the model (~4-8 GB for Llama 3.1)
- **Response time**: 5-30 seconds depending on model and CPU
- **Memory usage**: 4-16 GB depending on model
- **For faster responses**: Use `mistral` or `neural-chat` instead of `llama3.1`

## Model Comparison

| Model | Size | Speed | Quality | VRAM |
|-------|------|-------|---------|------|
| mistral | 7B | Fast | Good | 5GB |
| neural-chat | 7B | Fast | Good | 5GB |
| llama3.1 | 8B | Medium | Excellent | 8GB |
| dolphin-mixtral | 46B | Slow | Excellent | 12GB+ |

## Technical Details

- **GUI Framework**: Tkinter (cross-platform)
- **LLM Framework**: Ollama (local inference)
- **Speech Recognition**: SpeechRecognition + PocketSphinx (offline)
- **Text-to-Speech**: pyttsx3 (native platform voices)
- **Animation**: 60 FPS refresh rate
- **Eye Tracking**: Trigonometric calculations

## Credits

- Inspired by Microsoft Office Assistant "Clippy" (1997-2007)
- LLM powered by Meta's Llama 3.1
- Speech recognition via SpeechRecognition library
- Runs locally via Ollama

## License

This is a fun, educational project. Feel free to modify and share!

---

**Enjoy your AI-powered desktop companion!** 📎✨
# clippyLM
