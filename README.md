# Telegram Agent Template

Reusable foundation for building Telegram bots with Claude Agent SDK.

## Quick Start

### 1. Get Credentials

- **Telegram Bot Token**: Message @BotFather on Telegram, create a new bot
- **Your User ID**: Message @userinfobot on Telegram
- **Claude Authentication**: Run `claude-code` once to authenticate

### 2. Configure

```bash
cp .env.example .env
# Edit .env with your Telegram token and user ID
```

### 3. Run with Docker

```bash
docker-compose up -d
```

### 4. Develop Your Bot

Edit `handlers.py` to implement your bot's functionality. The core framework handles:
- ✅ Telegram connection
- ✅ Claude Agent SDK integration
- ✅ User authentication
- ✅ Conversation persistence
- ✅ Token tracking

You focus on your bot's unique logic.

## What's Included

### Core Framework (`core/`)
- `telegram_bot.py` - Base bot class with Telegram setup
- `claude_client.py` - Claude Agent SDK wrapper
- `auth.py` - User authorization
- `conversation_logger.py` - Session persistence
- `token_tracker.py` - Token usage tracking
- `session_index.py` - Session tracking across restarts

### Your Bot Implementation
- `bot.py` - Bot entry point (add your handlers)
- `handlers.py` - Handler implementations (your logic)
- `config.py` - Environment configuration

## Development

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run bot
python bot.py
```

### Docker Development

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## Architecture

This template uses a vendor directory pattern where framework code lives in `core/`. Each bot carries the core with it, making customization easy while keeping bots self-contained.

**To start a new bot:**
1. Click "Use this template" on GitHub
2. Clone your new repo
3. Configure `.env`
4. Implement handlers in `handlers.py`
5. Deploy with Docker

## License

MIT
