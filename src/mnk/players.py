import random  # brauchen wir damit RandomPlayer ein zufälliges Spielfeld aussucht

class Player:
    def __init__(self, name: str, player_number: int):
        self.name = name
        self.player_number = player_number 
    
    
    def choose_move(self, board):
        pass
    
    
class RandomPlayer(Player): #Player in Klammern für die Vererbung
    def __init__(self, name, player_number):
        super().__init__(name, player_number)  # mit super init sparen wir uns name und player_number wieder zu initialisieren es wird von class Player übernommen.
    
    
    def choose_move(self,board):
        pass