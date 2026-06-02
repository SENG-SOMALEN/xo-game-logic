# ============ state of game ============

class GameState:
    def __init__(self):
        
        self.board = [
            ["", "", ""],
            ["", "", ""],
            ["", "", ""]
        ]
        
        self.Curent_player = "X"

        self.game_state = "Playing"
        
        self.winner = None
        
        self.mode = "Two Player"


    # ***===== Function import from logic.py =====*** 

    def initialize(self):
        pass

    def reset(self):
        pass

    def switch_player(self):
        pass

    def update_cell(self):
        pass
