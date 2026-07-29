from src.utils.streamlit_utils import load_players


class PlayerRepository:

    @staticmethod
    def all():
        return load_players()

    @staticmethod
    def get(name):
        players = load_players()
        return players[players["player.name"] == name]