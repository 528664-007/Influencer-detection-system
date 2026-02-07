from __future__ import annotations

import math

from .models import ProfileMetrics


class InfluencerTier:
    MEGA = "mega"
    MACRO = "macro"
    MICRO = "micro"
    NANO = "nano"


def _normalize_followers(followers: int) -> float:
    """Smooth follower counts to avoid huge-account dominance."""
    return min(math.log10(max(followers, 1)) / 7.0, 1.0)


def _normalize_engagement(engagement_rate: float) -> float:
    return min(max(engagement_rate / 10.0, 0.0), 1.0)


def _normalize_activity(activity_rate: float) -> float:
    # 1.0 ~= posting once per day.
    return min(max(activity_rate, 0.0), 1.0)


def influencer_score(metrics: ProfileMetrics) -> float:
    """Return a 0-100 score describing influencer strength.

    Weighting emphasizes consistent engagement over raw audience size.
    """

    followers = _normalize_followers(metrics.followers)
    engagement = _normalize_engagement(metrics.engagement_rate)
    activity = _normalize_activity(metrics.activity_rate)

    score = (followers * 0.35 + engagement * 0.45 + activity * 0.20) * 100
    return round(score, 2)


def classify_tier(metrics: ProfileMetrics) -> str:
    if metrics.followers >= 1_000_000:
        return InfluencerTier.MEGA
    if metrics.followers >= 100_000:
        return InfluencerTier.MACRO
    if metrics.followers >= 10_000:
        return InfluencerTier.MICRO
    return InfluencerTier.NANO
