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
