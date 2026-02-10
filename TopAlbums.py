import pandas as pd


def load_scrobbles(path):
    df = pd.read_csv(path, header=None)
    df.columns = ["artist", "album", "track", "timestamp"]

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        format="mixed",
        dayfirst=False,
        errors="coerce"
    ) 
    df["year"] = df["timestamp"].dt.year
    return df


def compute_yearly_top50_albums(df):
    results = {}

    for year in sorted(df["year"].dropna().unique()):
        sub = df[df["year"] == year]

        counts = (
            sub.groupby(["album", "artist"])
            .size()
            .reset_index(name="scrobbles")
            .sort_values("scrobbles", ascending=False)
        )

        counts["rank"] = counts["scrobbles"].rank(
            method="first", ascending=False
        ).astype(int)

        # Only top 50
        results[year] = counts.nsmallest(50, "rank").reset_index(drop=True)

    return results


def add_rank_changes(yearly):
    """Adds a 'change' column comparing rank to previous year."""
    years = sorted(yearly.keys())

    for i in range(1, len(years)):
        prev_year = years[i - 1]
        year = years[i]

        prev_df = yearly[prev_year]
        curr_df = yearly[year]

        # Map album → previous rank
        prev_ranks = {
            (row["album"], row["artist"]): row["rank"]
            for _, row in prev_df.iterrows()
        }

        changes = []
        for _, row in curr_df.iterrows():
            key = (row["album"], row["artist"])
            curr_rank = row["rank"]

            if key not in prev_ranks:
                changes.append("new")
            else:
                diff = prev_ranks[key] - curr_rank
                if diff > 0:
                    changes.append(f"+{diff}")
                elif diff < 0:
                    changes.append(f"{diff}")
                else:
                    changes.append("0")

        yearly[year]["change"] = changes

    # First year has no change column
    return yearly


def print_output(yearly):
    print("\n==============================")
    print(" TOP 50 ALBUMS PER YEAR (WITH RANK MOVEMENT)")
    print("==============================")

    for year in sorted(yearly.keys()):
        print(f"\nYEAR {year}")

        df = yearly[year]

        for _, row in df.iterrows():
            change = row.get("change", "")
            if change == "new":
                change_str = " (new)"
            elif change == "0":
                change_str = " (=)"
            elif change == "":
                change_str = ""
            else:
                change_str = f" ({change})"

            print(
                f"{row['rank']:>2}. {row['album']} — {row['artist']} "
                f"({row['scrobbles']} plays){change_str}"
            )


def Execute_TA(path):
    df = load_scrobbles(path)
    yearly = compute_yearly_top50_albums(df)
    yearly = add_rank_changes(yearly)
    print_output(yearly)
