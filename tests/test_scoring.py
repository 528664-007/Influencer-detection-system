from influencer_detection import ProfileMetrics, classify_tier, detect_influencers, influencer_score


def test_influencer_score_rewards_engagement_and_activity() -> None:
    baseline = ProfileMetrics("base", followers=50_000, avg_likes=500, avg_comments=20, posts_last_30_days=5)
    strong = ProfileMetrics("strong", followers=50_000, avg_likes=4000, avg_comments=250, posts_last_30_days=25)

    assert influencer_score(strong) > influencer_score(baseline)


def test_tier_classification_boundaries() -> None:
    assert classify_tier(ProfileMetrics("nano", 9_999, 10, 1, 3)) == "nano"
    assert classify_tier(ProfileMetrics("micro", 10_000, 10, 1, 3)) == "micro"
    assert classify_tier(ProfileMetrics("macro", 100_000, 10, 1, 3)) == "macro"
    assert classify_tier(ProfileMetrics("mega", 1_000_000, 10, 1, 3)) == "mega"


def test_detect_influencers_filters_and_sorts() -> None:
    profiles = [
        ProfileMetrics("small", 8_000, 100, 10, 5),
        ProfileMetrics("mid", 150_000, 5000, 300, 20),
        ProfileMetrics("top", 3_000_000, 100000, 4000, 28),
    ]

    results = detect_influencers(profiles, minimum_score=40.0)
    assert [r.username for r in results] == ["top", "mid"]
