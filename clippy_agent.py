#!/usr/bin/env python3
"""
Clippy Desktop Agent - A nostalgic desktop companion
Cross-platform (Windows/macOS) animated assistant
"""

import tkinter as tk
from tkinter import font, simpledialog, messagebox
import math
import random
import platform
from datetime import datetime
import threading

try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False

class ClippyAgent:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Clippy Assistant")
        
        # Window setup for transparency and always-on-top
        self.root.attributes('-topmost', True)
        self.root.overrideredirect(True)  # Remove window decorations
        
        # Set transparency (different methods for different OS)
        if platform.system() == 'Windows':
            self.root.attributes('-transparentcolor', 'gray15')
            self.bg_color = 'gray15'
        else:  # macOS and Linux
            self.root.attributes('-alpha', 0.95)
            self.bg_color = 'systemTransparent'
        
        # Window size and position
        self.window_width = 250
        self.window_height = 300
        self.root.geometry(f"{self.window_width}x{self.window_height}+100+100")
        self.root.configure(bg=self.bg_color)
        
        # Canvas for drawing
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
        
        # Message state
        self.current_message = ""
        self.message_visible = False
        self.message_counter = 0
        
        # Dragging state
        self.dragging = False
        self.drag_x = 0
        self.drag_y = 0
        
        # Text-to-speech
        if TTS_AVAILABLE:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 150)
        
        # Message history
        self.user_messages = []
        
        # Clippy messages
        self.messages = [
            "It looks like you're\nwriting code!",
            "Can I help you\nwith that?",
            "Did you know?\nI'm written in Python!",
            "I see you're working\nhard today! ✨",
            "Remember to\ntake breaks!",
            "You're doing great!",
            "Miss me? 📎",
            "I'm back, baby!",
            "Ctrl+S is your friend!",
            "Have you tried\nturning it off\nand on again?",
            "I'm not just a\npaperclip, I'm\nyour paperclip!",
            "Productivity tip:\nHydrate! 💧",
        ]
        
        # Bind events
        self.canvas.bind('<Button-1>', self.start_drag)
        self.canvas.bind('<B1-Motion>', self.drag)
        self.canvas.bind('<ButtonRelease-1>', self.stop_drag)
        self.canvas.bind('<Button-3>', self.show_random_message)  # Right-click for message
        self.canvas.bind('<Button-2>', self.ask_for_input)  # Middle-click for user input
        self.root.bind('<Return>', self.ask_for_input)  # Press Enter for input
        
        # Start animation loop
        self.draw_clippy()
        self.animate()
        self.auto_message()
    
    def start_drag(self, event):
        """Start dragging the window"""
        self.dragging = True
        self.drag_x = event.x
        self.drag_y = event.y
    
    def drag(self, event):
        """Drag the window"""
        if self.dragging:
            x = self.root.winfo_x() + (event.x - self.drag_x)
            y = self.root.winfo_y() + (event.y - self.drag_y)
            self.root.geometry(f"+{x}+{y}")
    
    def stop_drag(self, event):
        """Stop dragging"""
        self.dragging = False
    
    def draw_clippy(self):
        """Draw the Clippy paperclip character"""
        self.canvas.delete('all')
        
        # Paperclip body (using multiple curves and lines)
        clippy_color = '#C0C0C0'  # Silver color
        outline_color = '#404040'
        
        # Main paperclip curves
        # Outer loop
        self.canvas.create_arc(40, 40, 110, 140, start=180, extent=180,
                              style=tk.ARC, width=8, outline=clippy_color)
        self.canvas.create_line(40, 90, 40, 180, width=8, fill=clippy_color)
        self.canvas.create_arc(40, 160, 90, 220, start=90, extent=180,
                              style=tk.ARC, width=8, outline=clippy_color)
        
        # Inner loop
        self.canvas.create_arc(60, 60, 110, 140, start=0, extent=180,
                              style=tk.ARC, width=6, outline=clippy_color)
        self.canvas.create_line(110, 100, 110, 170, width=6, fill=clippy_color)
        
        # Draw googly eyes
        self.draw_eyes()
        
        # Draw message bubble if visible
        if self.message_visible:
            self.draw_message_bubble()
    
    def draw_eyes(self):
        """Draw animated googly eyes"""
        eye_size = 20
        pupil_size = 8
        
        # Left eye
        left_eye_x, left_eye_y = 60, 80
        self.canvas.create_oval(
            left_eye_x - eye_size/2,
            left_eye_y - eye_size/2,
            left_eye_x + eye_size/2,
            left_eye_y + eye_size/2,
            fill='white',
            outline='black',
            width=2
        )
        
        # Right eye
        right_eye_x, right_eye_y = 90, 80
        self.canvas.create_oval(
            right_eye_x - eye_size/2,
            right_eye_y - eye_size/2,
            right_eye_x + eye_size/2,
            right_eye_y + eye_size/2,
            fill='white',
            outline='black',
            width=2
        )
        
        # Draw pupils (unless blinking)
        if not self.blink_state:
            # Left pupil
            self.canvas.create_oval(
                self.eye_left_pupil[0] - pupil_size/2,
                self.eye_left_pupil[1] - pupil_size/2,
                self.eye_left_pupil[0] + pupil_size/2,
                self.eye_left_pupil[1] + pupil_size/2,
                fill='black'
            )
            
            # Right pupil
            self.canvas.create_oval(
                self.eye_right_pupil[0] - pupil_size/2,
                self.eye_right_pupil[1] - pupil_size/2,
                self.eye_right_pupil[0] + pupil_size/2,
                self.eye_right_pupil[1] + pupil_size/2,
                fill='black'
            )
        else:
            # Blink - draw closed eyes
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
        """Draw speech bubble with message"""
        bubble_x = 130
        bubble_y = 50
        bubble_width = 110
        bubble_height = 80
        
        # Speech bubble
        self.canvas.create_oval(
            bubble_x, bubble_y,
            bubble_x + bubble_width, bubble_y + bubble_height,
            fill='white',
            outline='black',
            width=2
        )
        
        # Pointer
        points = [bubble_x + 10, bubble_y + 50,
                 bubble_x, bubble_y + 60,
                 bubble_x + 20, bubble_y + 55]
        self.canvas.create_polygon(points, fill='white', outline='black', width=2)
        
        # Message text
        self.canvas.create_text(
            bubble_x + bubble_width/2,
            bubble_y + bubble_height/2,
            text=self.current_message,
            font=('Arial', 9),
            justify='center',
            width=bubble_width - 10
        )
    
    def update_eye_position(self):
        """Update pupil position to follow mouse"""
        # Get mouse position relative to screen
        self.mouse_x = self.root.winfo_pointerx()
        self.mouse_y = self.root.winfo_pointery()
        
        # Get window position
        window_x = self.root.winfo_x()
        window_y = self.root.winfo_y()
        
        # Calculate relative mouse position
        rel_x = self.mouse_x - window_x
        rel_y = self.mouse_y - window_y
        
        # Update left eye pupil
        self.update_pupil(60, 80, rel_x, rel_y, self.eye_left_pupil)
        
        # Update right eye pupil
        self.update_pupil(90, 80, rel_x, rel_y, self.eye_right_pupil)
    
    def update_pupil(self, eye_x, eye_y, target_x, target_y, pupil):
        """Update a single pupil position"""
        max_distance = 6  # Maximum distance pupil can move from center
        
        # Calculate angle and distance to target
        dx = target_x - eye_x
        dy = target_y - eye_y
        angle = math.atan2(dy, dx)
        distance = min(math.sqrt(dx*dx + dy*dy) / 20, max_distance)
        
        # Update pupil position
        pupil[0] = eye_x + math.cos(angle) * distance
        pupil[1] = eye_y + math.sin(angle) * distance
    
    def show_random_message(self, event=None):
        """Show a random message"""
        self.current_message = random.choice(self.messages)
        self.message_visible = True
        self.message_counter = 0
        self.speak_message(self.current_message)
        self.draw_clippy()
    
    def ask_for_input(self, event=None):
        """Ask user for input via dialog"""
        user_input = simpledialog.askstring(
            "Talk to Clippy",
            "What would you like to say?"
        )
        
        if user_input:
            self.user_messages.append(user_input)
            response = self.generate_response(user_input)
            self.current_message = response
            self.message_visible = True
            self.message_counter = 0
            self.speak_message(response)
            self.draw_clippy()
    
    def generate_response(self, user_input):
        """Generate a response based on user input"""
        user_input_lower = user_input.lower()
        
        # Context-aware responses
        if any(word in user_input_lower for word in ['hello', 'hi', 'hey']):
            responses = [
                "Hello! I'm Clippy,\nyour digital assistant!",
                "Hey there! 👋\nHow can I help?",
                "Hi! Missed you!"
            ]
        elif any(word in user_input_lower for word in ['help', 'how', 'what', 'why']):
            responses = [
                "I'm here to help!\nJust ask away!",
                "That's a great\nquestion!",
                "Let me assist\nyou with that!"
            ]
        elif any(word in user_input_lower for word in ['thanks', 'thank you', 'ty']):
            responses = [
                "You're welcome!\nHappy to help!",
                "My pleasure!\nAnytime!",
                "Glad I could\nhelp! 😊"
            ]
        elif any(word in user_input_lower for word in ['bye', 'goodbye', 'see you']):
            responses = [
                "Goodbye! See you\nsoon! 👋",
                "Take care!\nI'll be here!",
                "See you later!\nStay productive!"
            ]
        elif any(word in user_input_lower for word in ['code', 'python', 'program']):
            responses = [
                "Oh, programming!\nMy favorite!",
                "I love coding!\nLet's build\nsomething great!",
                "Programming is\namazing! 💻"
            ]
        else:
            responses = [
                "That's interesting!\nTell me more!",
                "I see what you\nmean!",
                "Got it! 🤔",
                "Absolutely!\nI agree!",
                "That sounds\nawesome!"
            ]
        
        return random.choice(responses)
    
    def speak_message(self, message):
        """Speak the message using text-to-speech"""
        if not TTS_AVAILABLE:
            return
        
        # Run speech in a separate thread to avoid blocking UI
        def speak_thread():
            try:
                # Clean up message for speech (remove line breaks)
                clean_message = message.replace('\n', ' ')
                self.engine.say(clean_message)
                self.engine.runAndWait()
            except Exception as e:
                print(f"TTS Error: {e}")        
        thread = threading.Thread(target=speak_thread, daemon=True)
        thread.start()    
    def auto_message(self):
        """Automatically show messages periodically"""
        if random.random() < 0.002 and not self.message_visible:  # Low probability
            self.show_random_message()
        
        self.root.after(1000, self.auto_message)
    
    def animate(self):
        """Main animation loop"""
        # Update eye positions
        self.update_eye_position()
        
        # Handle blinking
        self.blink_counter += 1
        if self.blink_counter > 150:  # Blink every ~3 seconds
            self.blink_state = True
            if self.blink_counter > 155:  # Blink duration
                self.blink_state = False
                self.blink_counter = 0
        
        # Handle message timeout
        if self.message_visible:
            self.message_counter += 1
            if self.message_counter > 150:  # Show for ~3 seconds
                self.message_visible = False
                self.message_counter = 0
        
        # Redraw
        self.draw_clippy()
        
        # Schedule next frame (60 FPS)
        self.root.after(16, self.animate)
    
    def run(self):
        """Start the application"""
        self.root.mainloop()


if __name__ == "__main__":
    print("Starting Clippy Desktop Agent...")
    print("Controls:")
    print("- Left-click and drag to move")
    print("- Right-click for a random message")
    print("- Middle-click or press Enter to talk to Clippy")
    print("- Close window to exit")
    
    if not TTS_AVAILABLE:
        print("\n⚠️  pyttsx3 not installed. Install with: pip install pyttsx3")
        print("Messages will display but not speak.\n")
    
    app = ClippyAgent()
    app.run()
