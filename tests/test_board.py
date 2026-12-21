from mnk import Board


def test_place_freies_feld():
    b = Board(5, 5, 4)
    ergebnis = b.place(0, 0, 1)
    assert ergebnis
    assert b.array[0, 0] == 1

def test_place_besetztes_feld():
    b = Board(5, 5, 4)
    spieler_1 = b.place(0, 0, 1)
    spieler_2 = b.place(0, 0, 2)
    assert spieler_1
    assert not spieler_2
    assert b.array[0, 0] == 1

def test_place_ausserhalb():
    b = Board(5, 5, 4)
    ergebnis_falsche_zeile = b.place(5, 0, 1)
    ergebnis_falsche_spalte = b.place(2, 6, 2)
    ergebnis_negativ_zeile = b.place(-1, 0, 1)
    ergebnis_negativ_spalte = b.place(1, -2, 2)
    assert not ergebnis_falsche_zeile
    assert not ergebnis_falsche_spalte
    assert not ergebnis_negativ_zeile
    assert not ergebnis_negativ_spalte
    assert b.array.sum() == 0

def test_place_falscher_spieler():
    b = Board(5, 5, 4)
    falsche_spielernummer = b.place(2, 1, 7)
    assert not falsche_spielernummer
    assert b.array[2, 1] == 0
    