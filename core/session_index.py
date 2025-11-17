"""
Session index manager for persisting user session IDs across restarts
"""
import json
import logging
from pathlib import Path
from typing import Optional, Dict

logger = logging.getLogger(__name__)

DEFAULT_INDEX_PATH = Path.home() / ".claude" / "projects" / "session_index.json"


class SessionIndex:
    """Manages mapping of user IDs to active session IDs"""

    def __init__(self, index_path: Path = DEFAULT_INDEX_PATH):
        self.index_path = index_path
        self._ensure_directory()

    def _ensure_directory(self):
        """Ensure the index directory exists"""
        self.index_path.parent.mkdir(parents=True, exist_ok=True)

    def get_session_id(self, user_id: int) -> Optional[str]:
        """Get the active session ID for a user"""
        try:
            if self.index_path.exists():
                with open(self.index_path, 'r') as f:
                    index = json.load(f)
                    session_id = index.get(str(user_id))
                    if session_id:
                        logger.info(f"Loaded session_id {session_id} for user {user_id}")
                        return session_id
        except Exception as e:
            logger.error(f"Error loading session index: {e}")

        return None

    def set_session_id(self, user_id: int, session_id: str):
        """Set the active session ID for a user"""
        try:
            # Load existing index
            index = {}
            if self.index_path.exists():
                with open(self.index_path, 'r') as f:
                    index = json.load(f)

            # Update session for this user
            index[str(user_id)] = session_id

            # Save back to file
            with open(self.index_path, 'w') as f:
                json.dump(index, f, indent=2)

            logger.info(f"Saved session_id {session_id} for user {user_id}")

        except Exception as e:
            logger.error(f"Error saving session index: {e}")

    def clear_session_id(self, user_id: int):
        """Clear the session ID for a user (when they use /clear)"""
        try:
            if self.index_path.exists():
                with open(self.index_path, 'r') as f:
                    index = json.load(f)

                # Remove user's session
                if str(user_id) in index:
                    del index[str(user_id)]

                    # Save back to file
                    with open(self.index_path, 'w') as f:
                        json.dump(index, f, indent=2)

                    logger.info(f"Cleared session for user {user_id}")

        except Exception as e:
            logger.error(f"Error clearing session index: {e}")

    def get_all_sessions(self) -> Dict[str, str]:
        """Get all user -> session mappings"""
        try:
            if self.index_path.exists():
                with open(self.index_path, 'r') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Error reading session index: {e}")

        return {}
