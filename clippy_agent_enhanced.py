#!/usr/bin/env python3
"""
Enhanced Clippy Desktop Agent with Advanced Features
Includes: Voice, More Animations, Context Detection, LLM Integration
"""

import tkinter as tk
import math
import random
import platform
from datetime import datetime
import subprocess
import sys
import threading

# Optional: Text-to-speech (install with: pip install pyttsx3)
try:
    import pyttsx3
    VOICE_AVAILABLE = True
except ImportError:
    VOICE_AVAILABLE = False
    print("Voice features disabled. Install pyttsx3 for voice: pip install pyttsx3")

# Import LLM integration
try:
    from llm_integration import get_llm, get_clippy_response
    LLM_AVAILABLE = True
except ImportError:
    LLM_AVAILABLE = False
    print("LLM features disabled. Make sure llm_integration.py is in the same directory.")

# Import speech recognition for microphone input
try:
    import speech_recognition as sr
    SPEECH_RECOGNITION_AVAILABLE = True
except ImportError:
    SPEECH_RECOGNITION_AVAILABLE = False
    print("Speech recognition disabled. Install with: pip install SpeechRecognition")


class EnhancedClippyAgent:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Enhanced Clippy Assistant")
        
        # Window setup
        self.root.attributes('-topmost', True)
        self.root.overrideredirect(True)
        
        if platform.system() == 'Windows':
            self.root.attributes('-transparentcolor', 'gray15')
            self.bg_color = 'gray15'
        else:
            self.root.attributes('-alpha', 0.95)
            self.bg_color = 'systemTransparent'
        
        self.window_width = 250
        self.window_height = 300
        self.root.geometry(f"{self.window_width}x{self.window_height}+100+100")
        self.root.configure(bg=self.bg_color)
        
        # Canvas
        self.canvas = tk.Canvas(
            self.root,
            width=self.window_width,
            height=self.window_height,
            bg=self.bg_color,
            highlightthickness=0
        )
        self.canvas.pack()
        
        # Animation state
        self.mouse_x = 0
        self.mouse_y = 0
        self.eye_left_pupil = [65, 80]
        self.eye_right_pupil = [85, 80]
        self.blink_state = False
        self.blink_counter = 0
        
        # Bounce animation
        self.bounce_offset = 0
        self.bounce_direction = 1
        self.is_bouncing = False
        
        # Wave animation
        self.wave_frame = 0
        self.is_waving = False
        
        # Message state
        self.current_message = ""
        self.message_visible = False
        self.message_counter = 0
        
        # Dragging
        self.dragging = False
        self.drag_x = 0
        self.drag_y = 0
        
        # Voice engine
        global VOICE_AVAILABLE
        if VOICE_AVAILABLE:
            try:
                self.engine = pyttsx3.init()
                self.engine.setProperty('rate', 150)
                self.engine.setProperty('volume', 0.8)
            except:
                self.engine = None
                VOICE_AVAILABLE = False
        else:
            self.engine = None
        
        # Enhanced messages with context
        self.messages = {
            'general': [
                "It looks like you're\nwriting code!",
                "Can I help you\nwith that?",
                "You're doing great!",
                "Miss me? 📎",
                "I'm back, baby!",
            ],
            'productivity': [
                "Remember to\ntake breaks!",
                "Ctrl+S is your friend!",
                "Have you tried\nturning it off\nand on again?",
                "Productivity tip:\nHydrate! 💧",
                "Stand up and\nstretch!",
            ],
            'time': [
                "Good morning! ☀️",
                "Good afternoon! 🌤️",
                "Good evening! 🌙",
                "Time flies when\nyou're coding!",
            ],
            'encouragement': [
                "You got this! 💪",
                "Believe in yourself!",
                "One step at a time!",
                "You're amazing!",
            ]
        }
        
        # Context menu
        self.menu = tk.Menu(self.root, tearoff=0)
        self.menu.add_command(label="Say Hello", command=lambda: self.speak("Hello!"))
        self.menu.add_command(label="Bounce", command=self.start_bounce)
        self.menu.add_command(label="Wave", command=self.start_wave)
        self.menu.add_separator()
        self.menu.add_command(label="Toggle Voice", command=self.toggle_voice)
        self.menu.add_separator()
        self.menu.add_command(label="Exit", command=self.quit_app)
        
        # Bind events
        # Left click: make Clippy listen
        self.canvas.bind('<Button-1>', self.make_clippy_listen)
        # Command+Left click: ask Clippy a question
        self.canvas.bind('<Command-Button-1>', self.ask_question)
        # Right click and hold to drag
        self.canvas.bind('<Button-3>', self.start_drag)
        self.canvas.bind('<B3-Motion>', self.drag)
        self.canvas.bind('<ButtonRelease-3>', self.stop_drag)
        
        # Start loops
        self.draw_clippy()
        self.animate()
        self.auto_message()
        self.check_time()
    
    def quit_app(self):
        """Safely quit the application"""
        self.root.quit()
        self.root.destroy()
    
    def show_context_menu(self, event):
        """Show right-click context menu"""
        try:
            self.menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.menu.grab_release()
    
    def make_clippy_listen(self, event):
        """Left click: make Clippy listen (capture audio from microphone)"""
        self.current_message = "Listening..."
        self.message_visible = True
        self.message_counter = 0
        self.draw_clippy()
        
        # Capture audio in a background thread
        thread = threading.Thread(target=self.capture_audio, daemon=True)
        thread.start()
    
    def capture_audio(self):
        """Capture audio from microphone and process it"""
        if not SPEECH_RECOGNITION_AVAILABLE:
            self.current_message = "Speech not\navailable"
            return
        
        try:
            recognizer = sr.Recognizer()
            
            # Try to use microphone
            with sr.Microphone() as source:
                # Set up the recognizer for better accuracy
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Listen for audio (up to 10 seconds)
                self.current_message = "Listening..."
                self.draw_clippy()
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)
            
            # Show processing message
            self.current_message = "Processing..."
            self.draw_clippy()
            
            # Try to recognize speech using offline recognition first (PocketSphinx)
            text = None
            try:
                # Try offline recognition with PocketSphinx (no internet needed)
                text = recognizer.recognize_sphinx(audio)
                print(f"Recognized (offline): {text}")
            except sr.RequestError:
                # Fall back to Google Speech Recognition if offline fails
                try:
                    text = recognizer.recognize_google(audio)
                    print(f"Recognized (online): {text}")
                except sr.RequestError as e:
                    self.current_message = f"Error:\nNo internet"
                    self.speak("I need internet to process that.")
                    return
            except sr.UnknownValueValue:
                pass
            
            if text:
                # Generate response based on recognized text
                response = self.generate_response(text)
                self.current_message = response
                self.speak(response.replace('\n', ' '))
            else:
                self.current_message = "Sorry, I didn't\ncatch that."
                self.speak("Sorry, I didn't catch that.")
        
        except Exception as e:
            error_msg = str(e).lower()
            if "pyaudio" in error_msg or "microphone" in error_msg or "audio" in error_msg:
                self.current_message = "Mic not\navailable"
                self.speak("Microphone not available")
                print("❌ Microphone error - PyAudio may not be installed or device not available")
            else:
                self.current_message = "Error\noccurred"
                print(f"Audio error: {e}")
        
        self.message_counter = 0
    
    def ask_question(self, event):
        """Command+Left click: open text box for user to ask a question"""
        from tkinter import simpledialog
        
        question = simpledialog.askstring(
            "Ask Clippy",
            "What would you like to ask me?"
        )
        
        if question:
            # Generate a response based on the question
            response = self.generate_response(question)
            self.current_message = response
            self.message_visible = True
            self.message_counter = 0
            self.speak(response.replace('\n', ' '))
            self.draw_clippy()
    
    def generate_response(self, user_input):
        """Generate a contextual response to user input"""
        # Try to use LLM first if available
        if LLM_AVAILABLE:
            llm = get_llm()
            if llm and llm.is_available:
                llm_response = get_clippy_response(user_input)
                if llm_response:
                    return llm_response
        
        # Fallback to hardcoded responses
        user_input_lower = user_input.lower()
        
        # Keywords for different response types
        if any(word in user_input_lower for word in ['hello', 'hi', 'hey', 'greetings']):
            return random.choice([
                "Hello! 👋\nHow can I help?",
                "Hi there!\nGreat to see you!",
                "Hey! What's up?"
            ])
        elif any(word in user_input_lower for word in ['help', 'how', 'what', 'why', 'where']):
            return random.choice([
                "I'm here to\nhelp! Ask away!",
                "Great question!\nLet me think...",
                "That's a good\none!"
            ])
        elif any(word in user_input_lower for word in ['thanks', 'thank you', 'ty', 'appreciate']):
            return random.choice([
                "You're\nwelcome! 😊",
                "Happy to help!",
                "Anytime!"
            ])
        elif any(word in user_input_lower for word in ['code', 'python', 'program', 'debug', 'error']):
            return random.choice([
                "Programming is\nmy passion! 💻",
                "Let's debug\nthis together!",
                "Code looks\ngreat to me!"
            ])
        elif any(word in user_input_lower for word in ['bye', 'goodbye', 'see you', 'quit', 'exit']):
            return random.choice([
                "See you soon! 👋",
                "Take care!\nBe productive!",
                "Goodbye!\nMiss you!"
            ])
        else:
            return random.choice([
                "That's\ninteresting!",
                "I see! 🤔",
                "Got it!",
                "Absolutely!",
                "Tell me more!"
            ])
    
    def start_drag(self, event):
        self.dragging = True
        self.drag_x = event.x
        self.drag_y = event.y
    
    def drag(self, event):
        if self.dragging:
            x = self.root.winfo_x() + (event.x - self.drag_x)
            y = self.root.winfo_y() + (event.y - self.drag_y)
            self.root.geometry(f"+{x}+{y}")
    
    def stop_drag(self, event):
        self.dragging = False
    
    def start_bounce(self):
        """Start bounce animation"""
        self.is_bouncing = True
        self.bounce_offset = 0
        self.root.after(2000, self.stop_bounce)
    
    def stop_bounce(self):
        """Stop bounce animation"""
        self.is_bouncing = False
        self.bounce_offset = 0
    
    def start_wave(self):
        """Start wave animation"""
        self.is_waving = True
        self.wave_frame = 0
        self.root.after(2000, self.stop_wave)
    
    def stop_wave(self):
        """Stop wave animation"""
        self.is_waving = False
        self.wave_frame = 0
    
    def draw_clippy(self):
        """Draw animated Clippy with bounce/wave"""
        self.canvas.delete('all')
        
        # Apply bounce offset
        y_offset = int(math.sin(self.bounce_offset) * 10) if self.is_bouncing else 0
        
        # Apply wave rotation
        wave_angle = math.sin(self.wave_frame) * 15 if self.is_waving else 0
        
        clippy_color = '#C0C0C0'
        base_y = 40 + y_offset
        
        # Main paperclip (simplified for animation)
        self.canvas.create_arc(40, base_y, 110, base_y + 100, 
                              start=180, extent=180,
                              style=tk.ARC, width=8, outline=clippy_color)
        self.canvas.create_line(40, base_y + 50, 40, base_y + 140, 
                               width=8, fill=clippy_color)
        self.canvas.create_arc(40, base_y + 120, 90, base_y + 180, 
                              start=90, extent=180,
                              style=tk.ARC, width=8, outline=clippy_color)
        
        self.canvas.create_arc(60, base_y + 20, 110, base_y + 100, 
                              start=0, extent=180,
                              style=tk.ARC, width=6, outline=clippy_color)
        self.canvas.create_line(110, base_y + 60, 110, base_y + 130, 
                               width=6, fill=clippy_color)
        
        # Eyes
        self.draw_eyes(y_offset)
        
        # Message bubble
        if self.message_visible:
            self.draw_message_bubble()
    
    def draw_eyes(self, y_offset=0):
        """Draw animated googly eyes"""
        eye_size = 20
        pupil_size = 8
        base_y = 80 + y_offset
        
        # Left eye
        left_eye_x, left_eye_y = 60, base_y
        self.canvas.create_oval(
            left_eye_x - eye_size/2, left_eye_y - eye_size/2,
            left_eye_x + eye_size/2, left_eye_y + eye_size/2,
            fill='white', outline='black', width=2
        )
        
        # Right eye
        right_eye_x, right_eye_y = 90, base_y
        self.canvas.create_oval(
            right_eye_x - eye_size/2, right_eye_y - eye_size/2,
            right_eye_x + eye_size/2, right_eye_y + eye_size/2,
            fill='white', outline='black', width=2
        )
        
        # Pupils
        if not self.blink_state:
            self.canvas.create_oval(
                self.eye_left_pupil[0] - pupil_size/2,
                self.eye_left_pupil[1] + y_offset - pupil_size/2,
                self.eye_left_pupil[0] + pupil_size/2,
                self.eye_left_pupil[1] + y_offset + pupil_size/2,
                fill='black'
            )
            self.canvas.create_oval(
                self.eye_right_pupil[0] - pupil_size/2,
                self.eye_right_pupil[1] + y_offset - pupil_size/2,
                self.eye_right_pupil[0] + pupil_size/2,
                self.eye_right_pupil[1] + y_offset + pupil_size/2,
                fill='black'
            )
        else:
            # Blink
            self.canvas.create_line(
                left_eye_x - eye_size/2, left_eye_y,
                left_eye_x + eye_size/2, left_eye_y,
                width=2
            )
            self.canvas.create_line(
                right_eye_x - eye_size/2, right_eye_y,
                right_eye_x + eye_size/2, right_eye_y,
                width=2
            )
    
    def draw_message_bubble(self):
        """Draw speech bubble"""
        bubble_x = 130
        bubble_y = 50
        bubble_width = 110
        bubble_height = 80
        
        self.canvas.create_oval(
            bubble_x, bubble_y,
            bubble_x + bubble_width, bubble_y + bubble_height,
            fill='white', outline='black', width=2
        )
        
        points = [bubble_x + 10, bubble_y + 50,
                 bubble_x, bubble_y + 60,
                 bubble_x + 20, bubble_y + 55]
        self.canvas.create_polygon(points, fill='white', outline='black', width=2)
        
        self.canvas.create_text(
            bubble_x + bubble_width/2, bubble_y + bubble_height/2,
            text=self.current_message,
            font=('Arial', 9),
            justify='center',
            width=bubble_width - 10
        )
    
    def update_eye_position(self):
        """Update pupils to follow mouse"""
        self.mouse_x = self.root.winfo_pointerx()
        self.mouse_y = self.root.winfo_pointery()
        
        window_x = self.root.winfo_x()
        window_y = self.root.winfo_y()
        
        rel_x = self.mouse_x - window_x
        rel_y = self.mouse_y - window_y
        
        self.update_pupil(60, 80, rel_x, rel_y, self.eye_left_pupil)
        self.update_pupil(90, 80, rel_x, rel_y, self.eye_right_pupil)
    
    def update_pupil(self, eye_x, eye_y, target_x, target_y, pupil):
        """Update single pupil"""
        max_distance = 6
        
        dx = target_x - eye_x
        dy = target_y - eye_y
        angle = math.atan2(dy, dx)
        distance = min(math.sqrt(dx*dx + dy*dy) / 20, max_distance)
        
        pupil[0] = eye_x + math.cos(angle) * distance
        pupil[1] = eye_y + math.sin(angle) * distance
    
    def get_contextual_message(self):
        """Get message based on time of day"""
        hour = datetime.now().hour
        
        if 5 <= hour < 12:
            category = 'time'
            msg = self.messages['time'][0]  # Good morning
        elif 12 <= hour < 18:
            category = 'time'
            msg = self.messages['time'][1]  # Good afternoon
        elif 18 <= hour < 22:
            category = 'time'
            msg = self.messages['time'][2]  # Good evening
        else:
            category = random.choice(['general', 'productivity', 'encouragement'])
            msg = random.choice(self.messages[category])
        
        return msg
    
    def show_contextual_message(self, event=None):
        """Show contextual message"""
        self.current_message = self.get_contextual_message()
        self.message_visible = True
        self.message_counter = 0
        self.speak(self.current_message.replace('\n', ' '))
        self.draw_clippy()
    
    def speak(self, text):
        """Speak text using TTS"""
        if VOICE_AVAILABLE and self.engine:
            try:
                # Run in thread to avoid blocking
                import threading
                def speak_thread():
                    self.engine.say(text)
                    self.engine.runAndWait()
                
                thread = threading.Thread(target=speak_thread)
                thread.daemon = True
                thread.start()
            except:
                pass
    
    def toggle_voice(self):
        """Toggle voice on/off"""
        global VOICE_AVAILABLE
        if self.engine and VOICE_AVAILABLE:
            VOICE_AVAILABLE = False
            status = "disabled"
        elif self.engine:
            VOICE_AVAILABLE = True
            status = "enabled"
        else:
            return
        self.current_message = f"Voice {status}"
        self.message_visible = True
        self.message_counter = 0
    
    def auto_message(self):
        """Auto-show messages"""
        if random.random() < 0.001 and not self.message_visible:
            self.show_contextual_message()
        
        self.root.after(1000, self.auto_message)
    
    def check_time(self):
        """Check time for scheduled messages"""
        # Could add hourly reminders here
        self.root.after(60000, self.check_time)  # Check every minute
    
    def animate(self):
        """Main animation loop"""
        self.update_eye_position()
        
        # Blinking
        self.blink_counter += 1
        if self.blink_counter > 150:
            self.blink_state = True
            if self.blink_counter > 155:
                self.blink_state = False
                self.blink_counter = 0
        
        # Bouncing
        if self.is_bouncing:
            self.bounce_offset += 0.3
        
        # Waving
        if self.is_waving:
            self.wave_frame += 0.2
        
        # Message timeout
        if self.message_visible:
            self.message_counter += 1
            if self.message_counter > 150:
                self.message_visible = False
                self.message_counter = 0
        
        self.draw_clippy()
        self.root.after(16, self.animate)
    
    def run(self):
        """Start the application"""
        self.root.mainloop()


if __name__ == "__main__":
    print("Starting Enhanced Clippy Desktop Agent...")
    print("Controls:")
    print("- Left-click: Make Clippy listen (microphone)")
    print("- Command+Left-click: Ask Clippy a question (text)")
    print("- Right-click and drag: Move Clippy window")
    print("- Close window to exit")
    
    if SPEECH_RECOGNITION_AVAILABLE:
        print("\n🎤 Speech Recognition: Ready to listen!")
    else:
        print("\n⚠️  Speech recognition disabled.")
    
    if LLM_AVAILABLE:
        print("✨ LLM Mode: Clippy will use AI for intelligent responses!")
    else:
        print("⚠️  LLM not available. Using fallback responses.")
    
    if not VOICE_AVAILABLE:
        print("⚠️  pyttsx3 not installed. Install with: pip install pyttsx3")
    
    app = EnhancedClippyAgent()
    app.run()
