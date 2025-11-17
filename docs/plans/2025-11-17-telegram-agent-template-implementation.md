# Telegram Agent Template Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a reusable GitHub template for creating Telegram bots with Claude Agent SDK using vendor directory pattern.

**Architecture:** Vendor directory pattern with `core/` modules (telegram_bot, claude_client, auth, session management) extracted from health-manager. Skeleton bot.py and handlers.py with TODOs guide bot-specific implementation.

**Tech Stack:** python-telegram-bot, claude-agent-sdk, Docker, python-dotenv

---

## Task 1: Project Foundation

**Files:**
- Create: `docs/plans/.gitkeep`
- Create: `.gitignore`
- Create: `README.md`
- Create: `requirements.txt`

**Step 1: Create docs directory**

```bash
mkdir -p docs/plans
touch docs/plans/.gitkeep
```

**Step 2: Create .gitignore**

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
ENV/
env/

# Environment variables
.env

# Data directory
data/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
```

**Step 3: Create requirements.txt**

```
python-telegram-bot>=20.0
python-dotenv>=1.0.0
claude-agent-sdk>=0.1.0
```

**Step 4: Create README.md**

```markdown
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
```

**Step 5: Commit**

```bash
cd /home/ags/health-manager/telegram-agent-template
git add .
git commit -m "feat: add project foundation (README, .gitignore, requirements)"
```

---

## Task 2: Core Module - Session Components

**Source:** Copy from `/home/ags/health-manager/`

**Files:**
- Create: `core/__init__.py`
- Create: `core/conversation_logger.py`
- Create: `core/token_tracker.py`
- Create: `core/session_index.py`

**Step 1: Create core package**

```bash
mkdir -p core
touch core/__init__.py
```

**Step 2: Copy conversation_logger.py from health-manager**

```bash
cp /home/ags/health-manager/conversation_logger.py core/
```

**Step 3: Copy token_tracker.py from health-manager**

```bash
cp /home/ags/health-manager/token_tracker.py core/
```

**Step 4: Copy session_index.py from health-manager**

```bash
cp /home/ags/health-manager/session_index.py core/
```

**Step 5: Verify imports work**

Check that all imports in copied files are relative or properly handled:
- Run: `python -c "import core.conversation_logger; import core.token_tracker; import core.session_index"`
- Expected: No import errors

**Step 6: Commit**

```bash
git add core/
git commit -m "feat: add session management components from health-manager"
```

---

## Task 3: Core Module - Authorization

**Files:**
- Create: `core/auth.py`

**Step 1: Write auth.py**

```python
"""User authorization for Telegram bots."""
import logging
from typing import List
from telegram import Update

logger = logging.getLogger(__name__)


def check_authorized(user_id: str, allowed_ids: List[str]) -> bool:
    """
    Check if user is authorized.

    Args:
        user_id: Telegram user ID to check
        allowed_ids: List of allowed user IDs

    Returns:
        True if authorized, False otherwise
    """
    if user_id not in allowed_ids:
        logger.warning(f"Unauthorized access attempt from user {user_id}")
        return False
    return True


def require_auth(allowed_ids: List[str]):
    """
    Decorator to require authorization for handler functions.

    Args:
        allowed_ids: List of allowed user IDs

    Returns:
        Decorator function
    """
    def decorator(func):
        async def wrapper(update: Update, *args, **kwargs):
            user_id = str(update.effective_user.id)
            if not check_authorized(user_id, allowed_ids):
                return
            return await func(update, *args, **kwargs)
        return wrapper
    return decorator
```

**Step 2: Commit**

```bash
git add core/auth.py
git commit -m "feat: add user authorization module"
```

---

## Task 4: Core Module - Claude Client Wrapper

**Files:**
- Create: `core/claude_client.py`

**Step 1: Write claude_client.py**

```python
"""Claude Agent SDK wrapper with session management."""
import logging
from typing import Optional
from claude_agent_sdk import Agent
from .conversation_logger import ConversationLogger
from .token_tracker import TokenTracker
from .session_index import SessionIndex

logger = logging.getLogger(__name__)


class ClaudeClient:
    """Wrapper for Claude Agent SDK with conversation history."""

    def __init__(self):
        """Initialize Claude client with session management."""
        self.agent = Agent()
        self.conversation_logger = ConversationLogger()
        self.token_tracker = TokenTracker()
        self.session_index = SessionIndex()

    async def send_message(self, user_id: str, text: str) -> str:
        """
        Send message to Claude and get response.

        Args:
            user_id: Telegram user ID
            text: User message

        Returns:
            Claude's response text
        """
        # Get or create session
        session_id = self.session_index.get_active_session(user_id)
        if not session_id:
            session_id = self.session_index.create_session(user_id)

        # Load conversation history
        messages = self.conversation_logger.load_conversation(user_id, session_id)

        # Add user message
        messages.append({"role": "user", "content": text})

        # Send to Claude
        response = await self.agent.send_messages(messages)

        # Extract response text
        response_text = response.get("content", "")

        # Log conversation
        self.conversation_logger.log_message(user_id, session_id, "user", text)
        self.conversation_logger.log_message(user_id, session_id, "assistant", response_text)

        # Track tokens
        usage = response.get("usage", {})
        self.token_tracker.track(user_id, session_id, usage)

        return response_text

    def clear_session(self, user_id: str) -> None:
        """
        Archive current session and start fresh.

        Args:
            user_id: Telegram user ID
        """
        session_id = self.session_index.get_active_session(user_id)
        if session_id:
            self.conversation_logger.archive_session(user_id, session_id)
            self.session_index.clear_session(user_id)
            logger.info(f"Cleared session for user {user_id}")

    def get_token_usage(self, user_id: str) -> dict:
        """
        Get current token usage for user.

        Args:
            user_id: Telegram user ID

        Returns:
            Token usage dictionary with input/output counts
        """
        session_id = self.session_index.get_active_session(user_id)
        if not session_id:
            return {"input_tokens": 0, "output_tokens": 0}
        return self.token_tracker.get_usage(user_id, session_id)
```

**Step 2: Commit**

```bash
git add core/claude_client.py
git commit -m "feat: add Claude Agent SDK wrapper with session management"
```

---

## Task 5: Core Module - Base Bot Class

**Files:**
- Create: `core/telegram_bot.py`

**Step 1: Write telegram_bot.py**

```python
"""Base Telegram bot class with Claude integration."""
import logging
from typing import List, Callable
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes
)
from .claude_client import ClaudeClient
from .auth import check_authorized

logger = logging.getLogger(__name__)


class TelegramBot:
    """Base bot class with Telegram and Claude integration."""

    def __init__(self, token: str, allowed_user_ids: List[str]):
        """
        Initialize bot with authentication.

        Args:
            token: Telegram bot token
            allowed_user_ids: List of authorized user IDs
        """
        self.token = token
        self.allowed_user_ids = allowed_user_ids

        # Initialize application
        self.application = Application.builder().token(token).build()

        # Initialize Claude client
        self.agent = ClaudeClient()

        logger.info("Bot initialized")

    def check_auth(self, update: Update) -> bool:
        """
        Check if user is authorized.

        Args:
            update: Telegram update

        Returns:
            True if authorized, False otherwise
        """
        user_id = str(update.effective_user.id)
        return check_authorized(user_id, self.allowed_user_ids)

    def add_command_handler(self, command: str, handler: Callable):
        """
        Add command handler with bot context.

        Args:
            command: Command name (without /)
            handler: Async handler function(update, context, bot)
        """
        async def wrapped_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
            if not self.check_auth(update):
                return
            await handler(update, context, self)

        self.application.add_handler(CommandHandler(command, wrapped_handler))
        logger.info(f"Added command handler: /{command}")

    def add_message_handler(self, handler: Callable):
        """
        Add message handler with bot context.

        Args:
            handler: Async handler function(update, context, bot)
        """
        async def wrapped_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
            if not self.check_auth(update):
                return
            await handler(update, context, self)

        self.application.add_handler(
            MessageHandler(filters.TEXT & ~filters.COMMAND, wrapped_handler)
        )
        logger.info("Added message handler")

    def run(self):
        """Start the bot with polling."""
        logger.info("Starting bot polling...")
        self.application.run_polling(allowed_updates=Update.ALL_TYPES)
```

**Step 2: Commit**

```bash
git add core/telegram_bot.py
git commit -m "feat: add base Telegram bot class with Claude integration"
```

---

## Task 6: Configuration

**Files:**
- Create: `config.py`
- Create: `.env.example`

**Step 1: Write config.py**

```python
"""Environment configuration."""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Required configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN not set in environment")

# User authorization (comma-separated list of Telegram user IDs)
ALLOWED_USER_IDS_STR = os.getenv("ALLOWED_USER_IDS")
if not ALLOWED_USER_IDS_STR:
    raise ValueError("ALLOWED_USER_IDS not set in environment")
ALLOWED_USER_IDS = [uid.strip() for uid in ALLOWED_USER_IDS_STR.split(",")]

# Optional configuration with defaults
DATA_DIR = Path(os.getenv("DATA_DIR", "./data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Claude credentials read from ~/.claude/.credentials.json automatically
# No need to configure here
```

**Step 2: Write .env.example**

```bash
# Telegram Bot Token (get from @BotFather)
TELEGRAM_BOT_TOKEN=your_bot_token_here

# Allowed Telegram User IDs (comma-separated)
# Get your user ID from @userinfobot
ALLOWED_USER_IDS=123456789,987654321

# Data directory (optional, defaults to ./data)
DATA_DIR=./data

# Note: Claude API credentials are read from ~/.claude/.credentials.json
# Authenticate with: claude-code (run once to authenticate)
```

**Step 3: Commit**

```bash
git add config.py .env.example
git commit -m "feat: add configuration with environment variables"
```

---

## Task 7: Bot Entry Point Skeleton

**Files:**
- Create: `bot.py`

**Step 1: Write bot.py**

```python
#!/usr/bin/env python3
"""
Telegram Bot with Claude Agent SDK

Replace this description with your bot's purpose.
"""

import logging
from core.telegram_bot import TelegramBot
from config import TELEGRAM_BOT_TOKEN, ALLOWED_USER_IDS
import handlers

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


def main():
    """Start the bot."""
    # Initialize bot with core framework
    bot = TelegramBot(
        token=TELEGRAM_BOT_TOKEN,
        allowed_user_ids=ALLOWED_USER_IDS
    )

    # Register your commands
    # TODO: Add your command handlers here
    bot.add_command_handler("start", handlers.start_command)
    bot.add_command_handler("tokens", handlers.tokens_command)
    bot.add_command_handler("clear", handlers.clear_command)

    # Register message handler
    bot.add_message_handler(handlers.handle_message)

    # Start the bot
    logger.info("Starting bot...")
    bot.run()


if __name__ == "__main__":
    main()
```

**Step 2: Make executable**

```bash
chmod +x bot.py
```

**Step 3: Commit**

```bash
git add bot.py
git commit -m "feat: add bot entry point skeleton"
```

---

## Task 8: Handler Implementations

**Files:**
- Create: `handlers.py`

**Step 1: Write handlers.py**

```python
"""
Bot handler implementations.

TODO: Implement your bot's specific logic here.
"""
import logging
from telegram import Update
from telegram.ext import ContextTypes

logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE, bot):
    """
    Handle /start command.

    Args:
        update: Telegram update
        context: Telegram context
        bot: TelegramBot instance with agent, conversation_logger, token_tracker
    """
    # TODO: Customize your welcome message
    await update.message.reply_text(
        "Hello! I'm a Telegram bot powered by Claude.\n\n"
        "Commands:\n"
        "/tokens - View token usage\n"
        "/clear - Clear conversation context\n\n"
        "Send me a message and I'll respond using Claude."
    )


async def tokens_command(update: Update, context: ContextTypes.DEFAULT_TYPE, bot):
    """
    Handle /tokens command - show token usage.

    Args:
        update: Telegram update
        context: Telegram context
        bot: TelegramBot instance
    """
    user_id = str(update.effective_user.id)

    # Get token usage
    usage = bot.agent.get_token_usage(user_id)
    input_tokens = usage.get("input_tokens", 0)
    output_tokens = usage.get("output_tokens", 0)
    total_tokens = input_tokens + output_tokens

    # Calculate percentage (Claude context is 200k tokens)
    percentage = (total_tokens / 200000) * 100

    await update.message.reply_text(
        f"Token Usage:\n"
        f"Input: {input_tokens:,}\n"
        f"Output: {output_tokens:,}\n"
        f"Total: {total_tokens:,} ({percentage:.1f}% of context window)"
    )


async def clear_command(update: Update, context: ContextTypes.DEFAULT_TYPE, bot):
    """
    Handle /clear command - clear conversation context.

    Args:
        update: Telegram update
        context: Telegram context
        bot: TelegramBot instance
    """
    user_id = str(update.effective_user.id)

    # Clear session
    bot.agent.clear_session(user_id)

    await update.message.reply_text(
        "Conversation context cleared. Starting fresh!"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE, bot):
    """
    Handle general messages through Claude.

    Args:
        update: Telegram update
        context: Telegram context
        bot: TelegramBot instance
    """
    user_id = str(update.effective_user.id)
    user_message = update.message.text

    logger.info(f"User {user_id}: {user_message}")

    # Send to Claude and get response
    response = await bot.agent.send_message(user_id, user_message)

    logger.info(f"Bot response: {response}")

    # Send back to user
    await update.message.reply_text(response)


# TODO: Add your custom handlers below
# Example:
# async def custom_command(update: Update, context: ContextTypes.DEFAULT_TYPE, bot):
#     """Handle /custom command."""
#     await update.message.reply_text("Custom response")
```

**Step 2: Commit**

```bash
git add handlers.py
git commit -m "feat: add handler implementations with TODOs"
```

---

## Task 9: Docker Setup

**Files:**
- Create: `Dockerfile`
- Create: `docker-compose.yml`
- Create: `.dockerignore`

**Step 1: Write Dockerfile**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create data directory
RUN mkdir -p /app/data

CMD ["python", "bot.py"]
```

**Step 2: Write docker-compose.yml**

```yaml
version: '3.8'

services:
  bot:
    build: .
    container_name: telegram-bot
    restart: unless-stopped
    volumes:
      # Mount Claude credentials from host (read-only)
      - ~/.claude/.credentials.json:/root/.claude/.credentials.json:ro
      # Persist data directory
      - ./data:/app/data
    env_file:
      - .env
    environment:
      - DATA_DIR=/app/data
```

**Step 3: Write .dockerignore**

```
.git
.gitignore
.env
__pycache__
*.pyc
*.pyo
*.pyd
.Python
*.so
*.egg
*.egg-info
dist
build
data/
docs/
README.md
```

**Step 4: Commit**

```bash
git add Dockerfile docker-compose.yml .dockerignore
git commit -m "feat: add Docker setup for deployment"
```

---

## Task 10: GitHub Template Configuration

**Files:**
- Create: `.github/template.yml`

**Step 1: Create .github directory**

```bash
mkdir -p .github
```

**Step 2: Write template.yml**

```yaml
name: Telegram Agent Template
description: Reusable foundation for building Telegram bots with Claude Agent SDK
labels:
  - telegram-bot
  - claude
  - agent-sdk
  - template
```

**Step 3: Commit**

```bash
git add .github/template.yml
git commit -m "feat: configure as GitHub template repository"
```

---

## Task 11: Push and Configure GitHub

**Step 1: Push all commits**

```bash
git push origin master
```

**Step 2: Configure as template on GitHub**

Go to repository settings and enable "Template repository" checkbox, or use GitHub CLI:

```bash
gh repo edit --enable-template
```

**Step 3: Verify template setup**

```bash
gh repo view --web
```

Expected: Repository shows "Use this template" button

---

## Testing the Template

**Step 1: Test template creation**

From a different directory:
```bash
cd ~/
gh repo create test-bot --template albertgstoehl/telegram-agent-template --public --clone
cd test-bot
```

**Step 2: Verify structure**

```bash
ls -la
# Expected: core/, bot.py, handlers.py, config.py, .env.example, Dockerfile, docker-compose.yml, README.md
```

**Step 3: Test configuration**

```bash
cp .env.example .env
# Edit .env with test credentials
```

**Step 4: Test local run (optional)**

```bash
pip install -r requirements.txt
python bot.py
# Expected: "Starting bot..." or error about missing credentials
```

**Step 5: Clean up test**

```bash
cd ~/
rm -rf test-bot
gh repo delete test-bot --yes
```

---

## Success Criteria

- ✅ GitHub repository shows "Use this template" button
- ✅ Template creates new repo with all files
- ✅ README clearly explains setup process
- ✅ Core modules properly extracted from health-manager
- ✅ Bot skeleton runs with proper error messages if not configured
- ✅ Docker setup mirrors health-manager patterns
- ✅ Clear TODOs guide customization

## Next Steps After Implementation

1. Create first bot from template to validate workflow
2. Document any pain points in setup
3. Consider adding example bot implementations
4. Add GitHub Actions for testing (future enhancement)
