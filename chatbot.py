"""Main chatbot logic for interacting with OpenAI API."""

from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL, SYSTEM_PROMPT


class LLMChatbot:
    """A simple terminal-based LLM chatbot."""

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

    def chat(self, user_message: str) -> str:
        """
        Send a message to the chatbot and get a response.
        
        Args:
            user_message: The user's message
            
        Returns:
            The chatbot's response
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self.system_prompt
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ],
                temperature=0.7,
                max_tokens=500
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"
