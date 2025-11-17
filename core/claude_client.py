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
