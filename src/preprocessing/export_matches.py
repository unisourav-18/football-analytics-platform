from src.ingestion.load_matches import load_matches
from src.utils.paths import PROCESSED_DATA_DIR


def export_matches():

    matches = load_matches(
        competition_id=2,
        season_id=27
    )

    output = PROCESSED_DATA_DIR / "matches.parquet"

    matches.to_parquet(output, index=False)

    print(f"Saved {len(matches)} matches")
    print(output)


if __name__ == "__main__":
    export_matches()