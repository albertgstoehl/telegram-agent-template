from typing import Dict

class TokenTracker:
    """Track token usage per user in-memory."""

    def __init__(self):
        self.user_stats: Dict[int, Dict] = {}

    def track_message(self, user_id: int, usage: Dict) -> None:
        """Track tokens from a message."""
        if user_id not in self.user_stats:
            self.user_stats[user_id] = {
                "input_tokens": 0,
                "output_tokens": 0,
                "cache_read_tokens": 0,
                "cache_creation_tokens": 0
            }

        stats = self.user_stats[user_id]
        stats["input_tokens"] += usage.get("input_tokens", 0)
        stats["output_tokens"] += usage.get("output_tokens", 0)
        stats["cache_read_tokens"] += usage.get("cache_read_tokens", 0)
        stats["cache_creation_tokens"] += usage.get("cache_creation_tokens", 0)

    def get_stats(self, user_id: int) -> Dict:
        """Get current token stats for user."""
        if user_id not in self.user_stats:
            return {
                "input_tokens": 0,
                "output_tokens": 0,
                "cache_read_tokens": 0,
                "cache_creation_tokens": 0,
                "total_tokens": 0
            }

        stats = self.user_stats[user_id].copy()
        stats["total_tokens"] = (
            stats["input_tokens"] +
            stats["output_tokens"]
        )
        return stats

    def reset(self, user_id: int) -> None:
        """Reset token stats for user."""
        if user_id in self.user_stats:
            del self.user_stats[user_id]

    def get_percentage(self, user_id: int, limit: int = 200000) -> float:
        """Get percentage of context window used."""
        stats = self.get_stats(user_id)
        return (stats["total_tokens"] / limit) * 100
