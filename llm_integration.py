#!/usr/bin/env python3
"""
Lightweight LLM Integration for Clippy
Uses Ollama to connect to Llama models for intelligent responses
"""

import requests
import json
import time
from typing import Optional
import threading

class ClippyLLM:
    """Interface for connecting Clippy to local Llama models via Ollama"""
    
    def __init__(self, model: str = "llama3.1", timeout: int = 30):
        """
        Initialize the LLM interface
        
        Args:
            model: Model name (e.g., "llama3.1", "mistral", "llama2")
            timeout: Request timeout in seconds
        """
        self.model = model
        self.timeout = timeout
        self.base_url = "http://localhost:11434/api"
        self.is_available = self._check_connection()
        self.last_response = None
        self.response_callback = None
    
    def _check_connection(self) -> bool:
        """Check if Ollama server is running"""
        try:
            response = requests.get(f"{self.base_url}/tags", timeout=2)
            return response.status_code == 200
        except:
            return False
    
    def get_response(self, user_input: str, context: str = "") -> Optional[str]:
        """
        Get a response from the LLM
        
        Args:
            user_input: The user's question or input
            context: Optional context about what Clippy is doing
            
        Returns:
            Response string or None if LLM is unavailable
        """
        if not self.is_available:
            return None
        
        try:
            # Build the prompt
            system_prompt = """You are Clippy, a helpful and friendly AI assistant. 
You should respond briefly (1-2 sentences), helpfully, and with personality.
Keep responses concise and suitable for display in a small message bubble.
Use emojis occasionally to add personality."""
            
            if context:
                system_prompt += f"\nContext: {context}"
            
            prompt = f"{system_prompt}\n\nUser: {user_input}\nClippy:"
            
            # Call Ollama API
            response = requests.post(
                f"{self.base_url}/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": 0.7,
                },
                timeout=self.timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                result = data.get("response", "").strip()
                
                # Clean up the response
                result = self._clean_response(result)
                self.last_response = result
                return result
            
        except Exception as e:
            print(f"LLM Error: {e}")
        
        return None
    
    def get_response_async(self, user_input: str, context: str = "", 
                          callback=None) -> threading.Thread:
        """
        Get LLM response asynchronously (non-blocking)
        
        Args:
            user_input: The user's question
            context: Optional context
            callback: Function to call with response (thread-safe)
            
        Returns:
            Threading thread object
        """
        def fetch():
            response = self.get_response(user_input, context)
            if callback:
                callback(response)
        
        thread = threading.Thread(target=fetch, daemon=True)
        thread.start()
        return thread
    
    def _clean_response(self, response: str) -> str:
        """Clean and format LLM response for display"""
        # Remove extra whitespace
        response = response.strip()
        
        # Limit to 2-3 lines for display
        lines = response.split('\n')
        if len(lines) > 3:
            response = '\n'.join(lines[:3])
        
        # Remove any trailing punctuation issues
        if len(response) > 100:
            # Truncate long responses intelligently
            words = response.split()
            truncated = []
            for word in words:
                truncated.append(word)
                if len(' '.join(truncated)) > 80:
                    break
            response = ' '.join(truncated[:-1]) if len(truncated) > 1 else ' '.join(truncated)
            response += "..." if len(response) < len(response) else ""
        
        return response
    
    def generate_greeting(self) -> Optional[str]:
        """Generate a contextual greeting"""
        prompt = "Say a brief, friendly greeting as Clippy the assistant. Keep it to one sentence with an emoji."
        return self.get_response(prompt)
    
    def generate_encouragement(self) -> Optional[str]:
        """Generate encouraging message for a programmer"""
        prompt = "Give a brief, encouraging message to a programmer. One sentence, include an emoji."
        return self.get_response(prompt)
    
    def analyze_user_input(self, user_input: str) -> Optional[str]:
        """Analyze user input and generate an intelligent response"""
        context = "The user has asked you a question or made a statement."
        return self.get_response(user_input, context)
    
    def ensure_connection(self) -> bool:
        """Re-check and ensure connection to Ollama"""
        self.is_available = self._check_connection()
        return self.is_available


# Global LLM instance
_llm_instance: Optional[ClippyLLM] = None

def get_llm() -> Optional[ClippyLLM]:
    """Get or create the global LLM instance"""
    global _llm_instance
    if _llm_instance is None:
        _llm_instance = ClippyLLM()
    return _llm_instance

def get_clippy_response(user_input: str, context: str = "") -> Optional[str]:
    """Convenience function to get a response from Clippy's LLM"""
    llm = get_llm()
    if llm and llm.is_available:
        return llm.analyze_user_input(user_input)
    return None


if __name__ == "__main__":
    # Test the LLM
    print("Testing Clippy LLM Integration...\n")
    
    llm = ClippyLLM()
    
    if llm.is_available:
        print("✅ Ollama connection established!")
        print(f"Using model: {llm.model}\n")
        
        # Test greeting
        print("Testing greeting:")
        greeting = llm.generate_greeting()
        print(f"Response: {greeting}\n")
        
        # Test question
        print("Testing question response:")
        response = llm.analyze_user_input("How can I improve my Python code?")
        print(f"Response: {response}\n")
        
        # Test encouragement
        print("Testing encouragement:")
        encouragement = llm.generate_encouragement()
        print(f"Response: {encouragement}\n")
    else:
        print("❌ Could not connect to Ollama server.")
        print("Make sure Ollama is running: ollama serve")
