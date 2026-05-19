import pandas as pd
from pathlib import Path

VALID_EVENT_TYPES = {"click", "login", "scroll", "view", "purchase"}

df = pd.read_csv("data/raw/events.csv")

# Drop rows with any missing fields
df = df.dropna()

# Drop rows with invalid event_type
df = df[df["event_type"].str.lower().isin(VALID_EVENT_TYPES)]

# Drop rows with non-positive duration_seconds
df = df[df["duration_seconds"] > 0]

# Normalize timestamp to ISO 8601 (YYYY-MM-DDTHH:MM:SS)
def parse_ts(ts):
    return pd.to_datetime(ts, dayfirst=False).strftime("%Y-%m-%dT%H:%M:%S")

df["timestamp"] = df["timestamp"].apply(parse_ts)

Path("data/clean").mkdir(parents=True, exist_ok=True)
df.to_csv("data/clean/events.csv", index=False)
print(f"Clean: {len(df)} rows written.")
