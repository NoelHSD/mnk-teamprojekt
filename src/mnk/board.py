import numpy as np


class Board:
    def __init__(self, m, n, k):
        self.m = m  # Anzahl der Zeilen
        self.n = n  # Anzahl der Spalten
        self.k = k  # So viele "Steine" in einer Reihe braucht man zum gewinnen
        self.array = np.zeros(
            (m, n), dtype=int
        )  # dtype = int damit es keine Gleitzahlen sind (0 statt 0.)


    def place(self, row, col, player_number):
        row_ok = 0 <= row <= self.m - 1 # Das ist die Grenzprüfung. Minus 1, weil man bei 0 anfängt zu zählen: Die letzte Zeile ist immer die Anzahl der Zeilen minus 1
        col_ok = 0 <= col <= self.n - 1 # Hier gilt dasselbe wie bei den Zeilen
        if not row_ok or not col_ok: # Dann liegt das Feld nicht innerhalb des Boardes
            return False
        if not (player_number == 1 or player_number == 2):# Es gib nur zwei Spieler, einmal Spieler 1 und Spieler 2. Alle anderen Zahlen werden nicht angenommen
            return False 
        if self.array[row, col] == 0: # Prüfen ob das Feld frei ist
            self.array[row, col] = player_number # Feld besetzen bzw zuweisen
            return True
        else:
            return False

    def display(self):
        zeichen_dict = {0: ".", 1: "X", 2: "O"} # Zeichen um die 0, 1, 2 im array zu ersetzen und damit das board wie ein echtes Spiel ausschaut
        spalten = "abcdefghij" # Spaltenname, und bis j da unser grösstes Board 10 Spalten hat.
        print("   ", end="") # Drei Leerzeichen, damit die Buchstaben richtig über den Spalten platziert sind und end="" damit kein Zeilenumbruch kommt
        for spalte in range(self.n): # Geht jede Spalte durch
            print(spalten[spalte], end=" ") # Holt den Buchstaben für die jeweilige Spalte und fügt sie ohne Zeilenumbruch hinzu
        print()
        for zeile in range(self.m):
            if zeile < 9:
                print(" ", end="") # Wenn die Zahl unter 10 ist, dann wird davor eine Leerzeichen eingesetzt, damit die Zahlen untereinander stehen und nicht verschoben sind
            print(zeile + 1, end=" ") # Geht jede Zeile im Board durch 
            for spalte in range(self.n): # Gehe in dieser Zeile jede Spalte durch
                print(zeichen_dict[self.array[zeile, spalte]], end=" ") # Die Zeile holt die Zahl vom Brett, übersetzt sie in ein Zeichen und druckt es ohne Zeilenumbruch
            print() # Sie läuft erst, wenn die innere Schleife fertig ist, also wenn alle Spalten einer Zeile ersetzt sind. Sie ersetzt nichts, macht aber einen Zeilenumbruch