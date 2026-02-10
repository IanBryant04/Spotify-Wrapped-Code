import pandas as pd

def load_scrobbles(path):
    # Your standard LastFM CSV format
    df = pd.read_csv(path, header=None)
    df.columns = ["artist", "album", "track", "timestamp"]

    df["timestamp"] = df["timestamp"].astype(str).str.strip()
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    df["year"] = df["timestamp"].dt.year
    return df


def compute_yearly_top50(df):
    """Returns dict: year -> DataFrame of [track, artist, scrobbles, rank]."""

    results = {}

    for year in sorted(df["year"].unique()):
        subset = df[df["year"] == year]

        # Count by track+artist to avoid collisions with same-named songs
        counts = (
            subset.groupby(["track", "artist"])
            .size()
            .reset_index(name="scrobbles")
            .sort_values("scrobbles", ascending=False)
        )

        counts["rank"] = counts["scrobbles"].rank(method="first", ascending=False).astype(int)

        top50 = counts.nsmallest(50, "rank")
        results[year] = top50.reset_index(drop=True)

    return results


def compute_rank_movement(top50):
    """Builds:
        movement[(track, artist)] = {year: rank}
    """
    movement = {}

    for year, table in top50.items():
        for _, row in table.iterrows():
            key = (row["track"], row["artist"])
            movement.setdefault(key, {})[year] = int(row["rank"])

    return movement


def print_output(top50, movement):
    print("\n==============================")
    print(" TOP 50 SONGS PER YEAR")
    print("==============================")

    for year in sorted(top50.keys()):
        print(f"\nYEAR {year}")
        for _, row in top50[year].sort_values("rank").iterrows():
            print(f"{row['rank']:>2}. {row['track']} — {row['artist']} ({row['scrobbles']} plays)")

    print("\n==============================")
    print(" RANK CHANGES (Year to Year)")
    print("==============================")

    for (track, artist) in sorted(movement.keys()):
        years = sorted(movement[(track, artist)].keys())

        if len(years) <= 1:
            continue  # no movement possible

        print(f"\n{track} — {artist}:")

        prev_year = years[0]
        prev_rank = movement[(track, artist)][prev_year]

        for y in years[1:]:
            curr_rank = movement[(track, artist)][y]
            delta = prev_rank - curr_rank

            if delta > 0:
                change = f"up {delta}"
            elif delta < 0:
                change = f"down {abs(delta)}"
            else:
                change = "no change"

            print(f"  {prev_year} #{prev_rank} → {y} #{curr_rank} ({change})")

            prev_year = y
            prev_rank = curr_rank


def Execute_TS(path): #needs path
    df = load_scrobbles(path)
    top50 = compute_yearly_top50(df)
    movement = compute_rank_movement(top50)

    print_output(top50, movement)
    