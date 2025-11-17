import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

class ConversationLogger:
    """Manages conversation persistence in JSONL format."""

    def __init__(self, base_dir: str = "/app/data/conversation-archive"):
        self.base_dir = Path(base_dir)

    def _get_user_dir(self, user_id: int) -> Path:
        """Get directory for user's conversations."""
        user_dir = self.base_dir / f"user_{user_id}"
        user_dir.mkdir(parents=True, exist_ok=True)
        return user_dir

    def _get_active_file(self, user_id: int) -> Path:
        """Get path to active conversation file."""
        return self._get_user_dir(user_id) / "active.jsonl"

    def append_message(
        self,
        user_id: int,
        role: str,
        content: str,
        usage: Optional[Dict] = None
    ) -> None:
        """Append message to active conversation."""
        message = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "role": role,
            "content": content
        }

        if usage:
            message["usage"] = usage

        active_file = self._get_active_file(user_id)

        with open(active_file, "a") as f:
            f.write(json.dumps(message) + "\n")

    def get_conversation(self, user_id: int) -> List[Dict]:
        """Get all messages from active conversation."""
        active_file = self._get_active_file(user_id)

        if not active_file.exists():
            return []

        messages = []
        with open(active_file) as f:
            for line in f:
                messages.append(json.loads(line.strip()))

        return messages

    def archive_conversation(self, user_id: int) -> str:
        """Archive active conversation and start fresh."""
        active_file = self._get_active_file(user_id)

        if not active_file.exists():
            return None

        # Generate session ID with timestamp
        timestamp = datetime.utcnow().strftime("%Y-%m-%d_%H-%M-%S")
        session_id = f"sess_{timestamp}"

        # Rename to archived file
        archived_file = self._get_user_dir(user_id) / f"{session_id}.jsonl"
        active_file.rename(archived_file)

        return session_id
