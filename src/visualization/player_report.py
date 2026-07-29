import matplotlib.pyplot as plt

from src.analytics.player_summary import build_player_summary


def plot_top_passers():

    df = build_player_summary()

    top10 = df.nlargest(10, "passes_attempted")

    plt.figure(figsize=(10,6))

    plt.barh(
        top10["player.name"],
        top10["passes_attempted"]
    )

    plt.xlabel("Passes Attempted")
    plt.ylabel("Player")

    plt.title("Top 10 Passers - Premier League 2015/16")

    plt.tight_layout()

    plt.show()


if __name__ == "__main__":
    plot_top_passers()