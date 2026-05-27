"""Utility functions for the chatbot."""

import os
from pathlib import Path


class CommandHandler:
    """Handle special commands in the chatbot."""

    COMMANDS = {
        "/help": "Show available commands",
        "/clear": "Clear conversation history",
        "/status": "Show conversation status",
        "/save": "Save conversation history",
        "/load": "Load conversation history (usage: /load filename)",
        "/exit": "Exit the chatbot",
        "/new": "Start a new conversation",
        "/list": "List saved conversations"
    }

    @staticmethod
    def is_command(text: str) -> bool:
        """Check if text is a command."""
        return text.strip().startswith("/")

    @staticmethod
    def get_command(text: str) -> tuple:
        """
        Parse command and arguments.
        
        Returns:
            Tuple of (command, args)
        """
        parts = text.strip().split(maxsplit=1)
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else None
        return command, args

    @staticmethod
    def show_help() -> str:
        """Return help text."""
        help_text = "\n📋 Available Commands:\n"
        help_text += "-" * 40 + "\n"
        for cmd, desc in CommandHandler.COMMANDS.items():
            help_text += f"  {cmd:<10} - {desc}\n"
        help_text += "-" * 40 + "\n"
        return help_text

    @staticmethod
    def list_conversations() -> str:
        """List all saved conversations."""
        conv_dir = Path("conversations")
        if not conv_dir.exists():
            return "No saved conversations yet."
        
        files = list(conv_dir.glob("chat_history_*.json"))
        if not files:
            return "No saved conversations found."
        
        result = "\n💾 Saved Conversations:\n"
        result += "-" * 40 + "\n"
        for i, file in enumerate(sorted(files, reverse=True), 1):
            result += f"  {i}. {file.name}\n"
        result += "-" * 40 + "\n"
        return result


def format_response(text: str, is_bot: bool = True) -> None:
    """
    Format and print a response with better formatting.
    
    Args:
        text: The text to print
        is_bot: Whether this is a bot response
    """
    prefix = "🤖 Chatbot: " if is_bot else "👤 You: "
    
    # Print with color codes for better visibility (works in most terminals)
    if is_bot:
        print(f"\n{prefix}", end="")
        print(text)
        print()
    else:
        print(f"{prefix}{text}")


def wrap_text(text: str, width: int = 80) -> str:
    """
    Wrap text to a specific width.
    
    Args:
        text: Text to wrap
        width: Maximum line width
        
    Returns:
        Wrapped text
    """
    import textwrap
    return textwrap.fill(text, width=width)
