from mnk import Board

def test_display_veraendert_board():
    b = Board(5, 5, 4)
    b.array[0, 0] = 1
    summe_vorher = b.array.sum()
    b.display()
    summe_nachher = b.array.sum()
    assert summe_vorher == summe_nachher
    assert b.array[0, 0] == 1 # Der Test prüft, dass display() das Brett nur anzeigt und nichts daran verändert: Wir zählen vorher und nachher, und die Zahl muss gleich bleiben.
