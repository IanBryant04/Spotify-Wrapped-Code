import pandas as pd

def load_scrobbles(path):
    df = pd.read_csv(path, header=None)
    df.columns = ["artist", "album", "track", "timestamp"]

    df["timestamp"] = df["timestamp"].astype(str).str.strip()
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    df["year"] = df["timestamp"].dt.year
    return df


def compute_yearly_top20(df):
    """Returns dict: year -> DataFrame with columns [artist, scrobbles, rank]."""
    
    results = {}

    for year in sorted(df["year"].unique()):
        subset = df[df["year"] == year]

        counts = (
            subset.groupby("artist")
            .size()
            .reset_index(name="scrobbles")
            .sort_values("scrobbles", ascending=False)
        )

        counts["rank"] = counts["scrobbles"].rank(method="first", ascending=False).astype(int)

        top20 = counts.nsmallest(20, "rank")
        results[year] = top20.reset_index(drop=True)

    return results


def compute_rank_movement(top20):
    """Build dict: artist -> {year: rank}."""
    ranking = {}

    for year, table in top20.items():
        for _, row in table.iterrows():
            artist = row["artist"]
            rank = int(row["rank"])
            ranking.setdefault(artist, {})[year] = rank

    return ranking


def print_output(top20, movements):
    print("\n==============================")
    print(" TOP 20 ARTISTS PER YEAR")
    print("==============================")

    for year in sorted(top20.keys()):
        print(f"\nYEAR {year}")
        for _, row in top20[year].sort_values("rank").iterrows():
            print(f"{row['rank']:>2}. {row['artist']} ({row['scrobbles']} plays)")

    print("\n==============================")
    print(" RANK CHANGES (Year to Year)")
    print("==============================")

    for artist in sorted(movements.keys()):
        years = sorted(movements[artist].keys())
        if len(years) <= 1:
            continue

        print(f"\n{artist}:")

        prev_year = years[0]
        prev_rank = movements[artist][prev_year]

        for y in years[1:]:
            curr_rank = movements[artist][y]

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


def Execute_TART(path): #needs path
    df = load_scrobbles(path)
    top20 = compute_yearly_top20(df)
    movements = compute_rank_movement(top20)

    print_output(top20, movements)


