# Terminal LLM Chatbot

A simple command-line chatbot powered by OpenAI's language models.

## Features

- 🤖 Real-time chat with OpenAI's LLM
- 💬 Simple terminal interface
- 🎯 Stateless Q&A (no conversation memory)
- ⚙️ Easy configuration via environment variables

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

- Type your message and press Enter to chat
- Type `exit`, `quit`, or `q` to close the chatbot
- Press `Ctrl+C` to forcefully exit

### Example

```
==================================================
Terminal LLM Chatbot
==================================================
Type 'exit' or 'quit' to close the chatbot.

You: What is the capital of France?

Chatbot: The capital of France is Paris.

You: exit
Goodbye!
```

## File Structure

```
terminal-llm-chatbot/
├── main.py            # Entry point
├── chatbot.py         # Chatbot logic
├── config.py          # Configuration management
├── requirements.txt   # Python dependencies
├── .env               # Environment variables (not tracked by git)
├── .gitignore         # Git ignore rules
└── README.md          # Documentation
```

## Troubleshooting

### "OPENAI_API_KEY not found"

- Ensure you have a `.env` file with your API key
- Verify the key is correct from https://platform.openai.com/api-keys
- Make sure the `.env` file is in the project root

### Rate Limiting

- If you hit rate limits, OpenAI will return an error
- Check your API usage at https://platform.openai.com/account/usage/overview

### Connection Errors

- Verify your internet connection
- Check if OpenAI services are operational at https://status.openai.com/

## Future Enhancements

- [ ] Conversation memory (multi-turn chat)
- [ ] Streaming responses
- [ ] Save/load conversation history
- [ ] Multiple conversation threads
- [ ] Token counting
- [ ] Support for other LLM providers

## License

MIT
