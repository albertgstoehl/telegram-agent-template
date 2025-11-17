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
