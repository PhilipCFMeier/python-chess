import pytest

#requirements tests
#test if all required classes exist
def test_queen_class_exists():
    try:
        queen = Queen(1,1,True)
    except NameError:
        pytest.fail("Queen class does not exist")