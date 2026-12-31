import random as rd  # brauchen wir damit RandomPlayer ein zufälliges freies Spielfeld aussucht


class Player:
    def __init__(self, name: str, player_number: int):
        self.name = name
        self.player_number = player_number
        if (
            player_number != 1 and player_number != 2
        ):  # sind nur Spieler 1 und 2 erlaubt
            raise ValueError(
                "player_number muss 1 oder 2 sein."
            )  # Raise meldet den Fehler sofort, statt das Programm damit weiterlaufen zu lassen.

    def choose_move(self, board):
        pass


class RandomPlayer(
    Player
):  # Player in Klammern für die Vererbung # __init__ wird von Player geerbt und muss nicht neu geschrieben werden
    def choose_move(self, board):
        free_field = []  # Sammeln wir alle freien Felder.
        for row in range(board.m):  # loop durch die Anzahl der Zeilen (m)
            for col in range(board.n):  # loop durch die Anzahl der Spalten (n)
                if (
                    board.array[row, col] == 0
                ):  # 0 heißt das board ist frei, siehe class Board
                    free_field.append(
                        (row, col)
                    )  # Mit append sammelt man alle freien Felder in einer Liste, damit rd.choice danach eines davon aussuchen kann.
        return rd.choice(
            free_field
        )  # Zufälliges freies Feld als Tupel (Zeile, Spalte) zurückgeben
