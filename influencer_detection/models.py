from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ProfileMetrics:
    """Input metrics for a creator profile."""

    username: str
    followers: int
    avg_likes: float
    avg_comments: float
    posts_last_30_days: int

    @property
    def engagement_rate(self) -> float:
        """Engagement as percentage of followers."""
        if self.followers <= 0:
            return 0.0
        return ((self.avg_likes + self.avg_comments) / self.followers) * 100

    @property
    def activity_rate(self) -> float:
        """Posts per day over the past month."""
        return max(self.posts_last_30_days, 0) / 30.0
