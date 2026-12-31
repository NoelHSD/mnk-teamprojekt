import pytest  # brauchen wir um pytests durchzuführen

from mnk import Board, Player, RandomPlayer

"Test Player"


def test_player_number_invalid():  # Test ob ValueError ausgelöst wird, wenn Spieler nicht 1 oder 2 ist
    invalid_numbers = (-1, 0, 3, 4, 5, 6, 7, 8, 9)  # Spielernummern außer 1 und 2

    for (
        invalid_number
    ) in invalid_numbers:  # Test durchläuft die Schleife für jede einzelne Zahl
        with pytest.raises(
            ValueError
        ):  # Test soll zeigen, dass unser aktueller Code bei falscher Spielernummer ein ValueError auslöst
            Player("Spieler", invalid_number)  # Code der geprüft werden soll.


"Tests RandomPlayer"


def test_move_in_board():  # Test, um zu schauen, ob RandomPlayer immer einen Zug im Spielfeld wählt
    board = Board(6, 9, 3)  # Zeilen, Spalten, Anzahl der Steine für einen Sieg
    random_player = RandomPlayer(
        "Spieler", 1
    )  # str und int siehe class Player weil RandomPlayer davon erbt.
    for i in range(1000):  # wird 1000x getestet
        zug = random_player.choose_move(
            board
        )  # Schaut sich das Brett an und gibt ein freies Feld als (Zeile, Spalte) zurück.
        assert (
            0 <= zug[0] < 6
        )  # Zeile im Spielfeld   # [0],[1] wegen dem Tupel row, col
        assert 0 <= zug[1] < 9  # Spalte im Spielfeld


def test_full_board():  # Test was passiert wenn kein Feld frei ist.
    board = Board(10, 10, 10)  # Zeilen, Spalten, Anzahl der Steine für einen Sieg
    board.array[:, :] = (
        1  # Setzt alle Werte im Array auf 1 (Spieler 1), damit es kein freies Feld (0) mehr gibt.
    )
    random_player = RandomPlayer(
        "Spieler", 1
    )  # str und int siehe class Player weil RandomPlayer davon erbt.

    with pytest.raises(
        IndexError
    ):  # Test soll zeigen, dass unser aktueller Code bei leerer Liste einen IndexError auslöst
        random_player.choose_move(board)  # Code der geprüft werden soll.
