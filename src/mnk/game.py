from board import Board
from player import Player

class Game:
    def __init__(self, m: int, n: int, k: int, player1, player2):   #Speichert m,n,k
        self.m = m
        self.n = n
        self.k = k

        self.board = Board(m, n, k) #Erstellt das Board

        if player1.player_number != 1:  #Prüft ob player1 auch nummer 1 ist
            raise ValueError("player1 muss player_number 1 haben")
        self.player1 = player1  #Übernimmt Player 1
        if player2.player_number != 2:  #Prüft ob player2 auch nummer 2 ist
            raise ValueError("player2 muss player_number 2 haben")
        self.player2 = player2  #Übernimmt Player 2

    #Vorbereitung von Methode Start: