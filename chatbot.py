"""Main chatbot logic for interacting with OpenAI API."""

import json
from datetime import datetime
from pathlib import Path
from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL, SYSTEM_PROMPT


class LLMChatbot:
    """A terminal-based LLM chatbot with conversation memory."""

    def __init__(self, model: str = OPENAI_MODEL, system_prompt: str = SYSTEM_PROMPT):
        """
        Initialize the chatbot.
        
        Args:
            model: The OpenAI model to use (default: gpt-3.5-turbo)
            system_prompt: The system prompt for the chatbot
        """
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model = model
        self.system_prompt = system_prompt
        self.conversation_history = []
        self.message_count = 0

    def chat(self, user_message: str, stream: bool = False) -> str:
        """
        Send a message to the chatbot and get a response.
        
        Args:
            user_message: The user's message
            stream: Whether to stream the response (not yet implemented)
            
        Returns:
            The chatbot's response
        """
        try:
            # Add user message to history
            self.conversation_history.append({
                "role": "user",
                "content": user_message
            })
            
            # Build messages with system prompt
            messages = [
                {"role": "system", "content": self.system_prompt}
            ] + self.conversation_history
            
            # Get response from API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            assistant_message = response.choices[0].message.content
            
            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            self.message_count += 1
            return assistant_message
            
        except Exception as e:
            return f"Error: {str(e)}"

    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []
        self.message_count = 0

    def get_history_summary(self) -> dict:
        """Get a summary of the current conversation."""
        return {
            "message_count": self.message_count,
            "conversation_length": len(self.conversation_history),
            "model": self.model
        }

    def save_conversation(self, filename: str = None) -> str:
        """
        Save the current conversation to a JSON file.
        
        Args:
            filename: Name of the file to save to
            
        Returns:
            Path to the saved file
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"chat_history_{timestamp}.json"
        
        filepath = Path("conversations") / filename
        filepath.parent.mkdir(exist_ok=True)
        
        data = {
            "timestamp": datetime.now().isoformat(),
            "model": self.model,
            "system_prompt": self.system_prompt,
            "message_count": self.message_count,
            "conversation": self.conversation_history
        }
        
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        
        return str(filepath)

    def load_conversation(self, filename: str) -> bool:
        """
        Load a conversation from a JSON file.
        
        Args:
            filename: Name of the file to load from
            
        Returns:
            True if successful, False otherwise
        """
        filepath = Path("conversations") / filename
        
        try:
            with open(filepath, "r") as f:
                data = json.load(f)
            
            self.conversation_history = data.get("conversation", [])
            self.system_prompt = data.get("system_prompt", SYSTEM_PROMPT)
            self.message_count = data.get("message_count", 0)
            return True
        except FileNotFoundError:
            return False
