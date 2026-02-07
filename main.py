from __future__ import annotations

import argparse
import csv
from pathlib import Path

from influencer_detection import ProfileMetrics, detect_influencers


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Detect high-potential influencers")
    parser.add_argument("csv_file", type=Path, help="CSV with creator metrics")
    parser.add_argument("--minimum-score", type=float, default=45.0)
    return parser.parse_args()


def load_profiles(csv_file: Path) -> list[ProfileMetrics]:
    profiles: list[ProfileMetrics] = []
    with csv_file.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            profiles.append(
                ProfileMetrics(
                    username=row["username"],
                    followers=int(row["followers"]),
                    avg_likes=float(row["avg_likes"]),
                    avg_comments=float(row["avg_comments"]),
                    posts_last_30_days=int(row["posts_last_30_days"]),
                )
            )
    return profiles


def main() -> None:
    args = parse_args()
    profiles = load_profiles(args.csv_file)
    results = detect_influencers(profiles, minimum_score=args.minimum_score)

    if not results:
        print("No influencers matched the threshold.")
        return

    print("username,score,tier,engagement_rate")
    for item in results:
        print(f"{item.username},{item.score},{item.tier},{item.engagement_rate}")


if __name__ == "__main__":
    main()
