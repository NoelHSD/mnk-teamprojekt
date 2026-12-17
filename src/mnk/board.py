import numpy as np

class Board:
    def __init__(self, m, n, k):
        self.m = m # Anzahl der Zeilen
        self.n = n # Anzahl der Spalten
        self.k = k # So viele "Steine" in einer Reihe braucht man zum gewinnen
        self.array = np.zeros((m, n), dtype=int) # dtype = int damit es keine Gleitzahlen sind (0 statt 0.)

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