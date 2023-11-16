import pytest

#requirements tests
#test if all required classes exist
def test_queen_class_exists():
    try:
        queen = Queen(1,1,True)
    except NameError:
        pytest.fail("Queen class does not exist")

def test_king_class_exists():
    try:
        king = King(1,1,True)
    except NameError:
        pytest.fail("King class does not exist")

def test_piece_class_exists():
    try:
        piece = Piece(1,1,True)
    except NameError:
        pytest.fail("Piece class does not exist")