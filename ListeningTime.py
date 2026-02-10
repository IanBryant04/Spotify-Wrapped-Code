import pandas as pd
from datetime import timedelta


def load_scrobbles(path):
    df = pd.read_csv(path, header=None)
    df.columns = ["artist", "album", "track", "timestamp"]

    df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            format="mixed",
            dayfirst=False,
            errors="coerce"
        ) 
    df["date"] = df["timestamp"].dt.date

    return df


def compute_hours_per_day(df):
    AVG_TRACK_MINUTES = 3.5

    daily_counts = df.groupby("date").size()
    hours = (daily_counts * AVG_TRACK_MINUTES) / 60.0

    return hours


def compute_streaks(df):
    clean = df.dropna(subset=["date"])

    # Convert everything to pure date objects
    days = sorted(pd.to_datetime(clean["date"]).dt.date.unique())

    if not days:
        return 0, 0

    longest = 1
    current = 1

    for i in range(1, len(days)):
        if days[i] == days[i-1] + timedelta(days=1):
            current += 1
            longest = max(longest, current)
        else:
            current = 1

    return longest, current


def listening_habits(df):
    habits = {}

    habits["total_scrobbles"] = len(df)
    habits["unique_artists"] = df["artist"].nunique()
    habits["unique_albums"] = df["album"].nunique()
    habits["unique_tracks"] = df["track"].nunique()

    habits["busiest_day"] = (df.groupby("date").size().sort_values(ascending=False).head(1))

    habits["busiest_hour"] = (df["timestamp"].dt.hour.value_counts().sort_values(ascending=False).head(1))

    return habits

def print_output(hours, streaks, habits):
    """
    print("\n==============================")
    print(" LISTENING HOURS PER DAY")
    print("==============================")
    #for d, h in hours.items(): #prints every day
        #print(f"{d}: {h:.2f} hours")
     """

    print("\n==============================")
    print(" LONGEST STREAKS")
    print("==============================")
    print(f"Longest streak: {streaks[0]} days")
    print(f"Current streak: {streaks[1]} days")

    print("\n==============================")
    print(" LISTENING HABITS SUMMARY")
    print("==============================")
    print(f"Total scrobbles:    {habits['total_scrobbles']} Songs")
    print(f"Unique artists:     {habits['unique_artists']} Artists")
    print(f"Unique albums:      {habits['unique_albums']} Albums")
    print(f"Unique tracks:      {habits['unique_tracks']} Tracks")
    print(f"Busiest day:\n{habits['busiest_day']}")


def Execute_LT(path):

    df = load_scrobbles(path)
    hours = compute_hours_per_day(df)
    streaks = compute_streaks(df)
    habits = listening_habits(df)

    print_output(hours, streaks, habits)


