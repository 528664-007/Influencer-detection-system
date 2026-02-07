# Influencer-detection-system

A lightweight Python toolkit and CLI for scoring creator accounts using audience size, engagement, and activity.

## What was completed

The repository was missing implementation code. It now includes:

- A typed domain model for creator metrics.
- A scoring engine that outputs a normalized 0-100 influence score.
- Tier classification (`nano`, `micro`, `macro`, `mega`).
- A filtering pipeline to identify high-potential influencers.
- A command-line interface for processing CSV data.
- Unit tests for scoring, tier boundaries, and filtering behavior.

## CSV input format

```csv
username,followers,avg_likes,avg_comments,posts_last_30_days
creator_a,120000,3200,220,18
creator_b,9500,430,24,9
```

## Usage

```bash
python main.py data.csv --minimum-score 45
```

Output:

```text
username,score,tier,engagement_rate
creator_a,61.94,macro,2.85
```

## Run tests

```bash
pytest -q
```
