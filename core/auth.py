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
