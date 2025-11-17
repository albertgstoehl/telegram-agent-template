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
