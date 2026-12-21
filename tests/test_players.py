from mnk import Board, RandomPlayer


def test_zug_im_spielfeld():  # Test, um zu schauen, ob RandomPlayer immer einen Zug im Spielfeld wählt 
    board = Board(6, 9, 3)  # Zeilen, Spalten, Anzahl der Steine für einen Sieg
    random_player = RandomPlayer("Spieler", 1) # str und int siehe class Player weil RandomPlayer davon erbt.
    for i in range(1000): # wird 1000x getestet 
        zug = random_player.choose_move(board) # Schaut sich das Brett an und gibt ein freies Feld als (Zeile, Spalte) zurück.
        assert 0 <= zug[0] < 6  # Zeile im Spielfeld   # [0],[1] wegen dem Tupel row, col
        assert 0 <= zug[1] < 9  # Spalte im Spielfeld
