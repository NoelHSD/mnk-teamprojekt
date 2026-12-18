import numpy as np

class Board:
    def __init__(self, m, n, k):
        self.m = m # Anzahl der Zeilen
        self.n = n # Anzahl der Spalten
        self.k = k # So viele "Steine" in einer Reihe braucht man zum gewinnen
        self.array = np.zeros((m, n), dtype=int) # dtype = int damit es keine Gleitzahlen sind (0 statt 0.)

    def place(self, row, col, player_number):
        row_ok = 0 <= row <= self.m - 1 # Das ist die Grenzprüfung. Minus 1, weil man bei 0 anfängt zu zählen: Die letzte Zeile ist immer die Anzahl der Zeilen minus 1
        col_ok = 0 <= col <= self.n - 1 # Hier gilt dasselbe wie bei den Zeilen
        if not row_ok or not col_ok: # Dann liegt das Feld nicht innerhalb des Boardes
            return False
        player_number_ok = 1 <= player_number <= 2 # Es gib nur zwei Spieler, einmal Spieler 1 und Spieler 2. Alle anderen Zahlen werden nicht angenommen
        if not player_number_ok: # Dann ist es kein gültiger Spieler
            return False
        if self.array[row, col] == 0: # Prüfen ob das Feld frei ist
            self.array[row, col] = player_number # Feld besetzen bzw zuweisen
            return True
        else:
            return False