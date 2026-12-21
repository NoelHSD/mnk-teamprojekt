import numpy as np


class Board:
    def __init__(self, m, n, k):
        self.m = m  # Anzahl der Zeilen
        self.n = n  # Anzahl der Spalten
        self.k = k  # So viele "Steine" in einer Reihe braucht man zum gewinnen
        self.array = np.zeros(
            (m, n), dtype=int
        )  # dtype = int damit es keine Gleitzahlen sind (0 statt 0.)
