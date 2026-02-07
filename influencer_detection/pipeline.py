from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List

from .models import ProfileMetrics
from .scoring import classify_tier, influencer_score


@dataclass(frozen=True)
class InfluencerResult:
    username: str
    score: float
    tier: str
    engagement_rate: float


def detect_influencers(
    profiles: Iterable[ProfileMetrics], minimum_score: float = 45.0
) -> List[InfluencerResult]:
    """Score and filter profiles by a minimum influence threshold."""

    results: list[InfluencerResult] = []
    for profile in profiles:
        score = influencer_score(profile)
        if score < minimum_score:
            continue
        results.append(
            InfluencerResult(
                username=profile.username,
                score=score,
                tier=classify_tier(profile),
                engagement_rate=round(profile.engagement_rate, 2),
            )
        )

    return sorted(results, key=lambda item: item.score, reverse=True)
