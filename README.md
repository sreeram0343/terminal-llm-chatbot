# Terminal LLM Chatbot

A powerful command-line chatbot powered by OpenAI's language models with conversation memory and advanced features.

## Features

- 🤖 Real-time chat with OpenAI's LLM
- 💬 **Conversation Memory** - Multi-turn chat with context awareness
- 📋 Command support (`/help`, `/clear`, `/save`, `/load`, etc.)
- 💾 Save and load conversation history
- ⚙️ Easy configuration via environment variables
- 📊 Conversation status tracking
- 🎯 Customizable system prompts

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your-api-key-here
OPENAI_MODEL=gpt-3.5-turbo
SYSTEM_PROMPT=You are a helpful assistant. Provide clear and concise answers.
```

**Required:**
- `OPENAI_API_KEY` - Your OpenAI API key (get one at https://platform.openai.com/api-keys)

**Optional:**
- `OPENAI_MODEL` - Model to use (default: `gpt-3.5-turbo`)
  - Other options: `gpt-4`, `gpt-4-turbo`, etc.
- `SYSTEM_PROMPT` - System prompt for the chatbot (default: helpful assistant)

## Usage

Run the chatbot:

```bash
python main.py
```

### Commands

| Command | Description |
|---------|-------------|
| `/help` | Show all available commands |
| `/clear` | Clear conversation history and start fresh |
| `/new` | Start a new conversation |
| `/status` | Show conversation statistics |
| `/save [filename]` | Save current conversation to a file |
| `/load <filename>` | Load a previously saved conversation |
| `/list` | List all saved conversations |
| `/exit` | Exit the chatbot |

### Example Session

```
==================================================
🤖 Terminal LLM Chatbot
==================================================
Type '/help' for commands or start chatting!

You: What is machine learning?

🤖 Chatbot: Machine learning is a subset of artificial intelligence 
that enables systems to learn and improve from experience without being 
explicitly programmed...

You: Can you explain neural networks?

🤖 Chatbot: Neural networks are computing systems inspired by biological
neural networks...
[Previous context is remembered!]

You: /save ml_discussion

💾 Conversation saved to: conversations/chat_history_20260527_143022.json

You: /status

📊 Conversation Status:
  Messages exchanged: 4
  Model: gpt-3.5-turbo

You: /exit

👋 Goodbye!
```

## Key Features Explained

### 💬 Conversation Memory

The chatbot maintains conversation history, so it understands context from previous messages. Each follow-up question is aware of what you discussed earlier.

```
You: Tell me about Python
Chatbot: [Explains Python...]

You: What are its use cases?
Chatbot: [Answers with Python-specific use cases - context is remembered!]
```

### 💾 Save/Load Conversations

Save interesting conversations and load them later:

```bash
/save interesting_discussion.json
/load interesting_discussion.json
```

Saved conversations are stored in the `conversations/` directory as JSON files.

### 📊 Conversation Status

Track how many messages you've exchanged:

```
/status
```

Shows message count and the model being used.

## File Structure

```
terminal-llm-chatbot/
├── main.py               # Entry point
├── chatbot.py            # Chatbot logic with memory
├── utils.py              # Command handler & utilities
├── config.py             # Configuration management
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (not tracked)
├── .gitignore            # Git ignore rules
├── conversations/        # Saved conversation history (auto-created)
└── README.md             # Documentation
```

## Troubleshooting

### "OPENAI_API_KEY not found"

- Ensure you have a `.env` file with your API key
- Verify the key is correct from https://platform.openai.com/api-keys
- Make sure the `.env` file is in the project root

### Rate Limiting

- If you hit rate limits, OpenAI will return an error
- Check your API usage at https://platform.openai.com/account/usage/overview

### Conversation Not Loading

- Ensure the filename is correct
- Check that the file exists in the `conversations/` directory
- Use `/list` to see available conversations

## Performance Tips

- **Clear history periodically** - Long conversation histories may slow down API responses
- **Use `/status`** - Monitor your conversation size
- **Choose appropriate models** - `gpt-3.5-turbo` is faster and cheaper than `gpt-4`

## Future Enhancements

- [ ] Streaming responses for faster output
- [ ] Token counting to monitor API costs
- [ ] Support for other LLM providers (Claude, Ollama, etc.)
- [ ] Conversation search functionality
- [ ] Multiple conversation threads
- [ ] Custom system prompts per conversation

## License

MIT
