import pytest
import types
import os
from  vector import *
from chess_puzzle import *

def test_location2index1():
    assert location2index("e2") == (5,2)

def test_index2location1():
    assert index2location(5,2) == "e2"


wq1 = Queen(4,4,True)
wk1 = King(3,5,True)
wq2 = Queen(3,1,True)

bq1 = Queen(5,3,False)
bk1 = King(2,3,False)


B1 = (5, [wq1, wk1, wq2, bq1, bk1])

"""
  ♔  
   ♕ 
 ♚  ♛
     
  ♕  
"""

def test_is_piece_at1():
    assert is_piece_at(2,2, B1) == False

def test_piece_at1():
    assert piece_at(3,1, B1) == wq2

def test_can_reach1():
    assert wq1.can_reach(5,4, B1) == True

def test_can_reach2():
    assert wq1.can_reach(1,3, B1) == False

def test_can_move_to1():
    assert wq1.can_move_to(5,4, B1) == False

def test_move_to1():
    wk1a = King(4,5, True)

    Actual_B = wk1.move_to(4,5, B1)
    Expected_B = (5, [wq1, wk1a, wq2, bq1, bk1])

    #check if actual board has same contents as expected 
    assert Actual_B[0] == 5

    for piece1 in Actual_B[1]: #we check if every piece in Actual_B is also present in Expected_B; if not, the test will fail
        found = False
        for piece in Expected_B[1]:
            if piece.pos_x == piece1.pos_x and piece.pos_y == piece1.pos_y and piece.side == piece1.side and type(piece) == type(piece1):
                found = True
        assert found


    for piece in Expected_B[1]:  #we check if every piece in Expected_B is also present in Actual_B; if not, the test will fail
        found = False
        for piece1 in Actual_B[1]:
            if piece.pos_x == piece1.pos_x and piece.pos_y == piece1.pos_y and piece.side == piece1.side and type(piece) == type(piece1):
                found = True
        assert found


def test_is_check1():
    B2 = (5, [wk1, wq2, bq1, bk1])
    assert is_check(True, B2) == True

def test_is_checkmate1():
    B2 = (5, [wk1, wq2, bq1, bk1])
    assert is_checkmate(True, B2) == False

def test_read_board1():
    B = read_board("board_examp.txt")
    assert B[0] == 5
    printPiece(B[1])
    for piece in B[1]:  #we check if every piece in B is also present in B1; if not, the test will fail
        found = False
        for piece1 in B1[1]:
            if piece.pos_x == piece1.pos_x and piece.pos_y == piece1.pos_y and piece.side == piece1.side and type(piece) == type(piece1):
                found = True
        assert found

    for piece1 in B1[1]: #we check if every piece in B1 is also present in B; if not, the test will fail
        found = False
        for piece in B[1]:
            if piece.pos_x == piece1.pos_x and piece.pos_y == piece1.pos_y and piece.side == piece1.side and type(piece) == type(piece1):
                found = True
        assert found


def test_conf2unicode1():
    assert conf2unicode(B1).rstrip("\n") == "  ♔  \n   ♕ \n ♚  ♛\n     \n  ♕  "

'''
def test_validate_file_fails():
    try:
        validate_file("board_examp.txt")
    except PlainConfigurationError as e:
        return

    pytest.fail("validate_file should have raised an exception")
'''

def test_validate_file_passes():
    try:
        validate_file("board_examp_valid.txt")
    except PlainConfigurationError as e:
        pytest.fail(f"validate_file raised exception {e.msg}")

def test_unicode_representation():
    assert wq1.unicode_representation() == "♕"
    assert wk1.unicode_representation() == "♔"
    assert wq2.unicode_representation() == "♕"
    assert bq1.unicode_representation() == "♛"
    assert bk1.unicode_representation() == "♚"

#test save_board
save_board_test_filename = "examp_save_function_test_remove.txt"
delete_test_file = True

def cleanup():
    if delete_test_file:
        os.remove(save_board_test_filename)

def test_save_board1():
    path = Path(save_board_test_filename)
    save_board(save_board_test_filename, B1)
    assert path.is_file() == True
    cleanup()

def test_save_board2():
    path = Path(save_board_test_filename)
    save_board(save_board_test_filename, B1)

    board = read_board(save_board_test_filename)

    assert compare_boards(B1, board) == True
    cleanup()

def test_save_board3():
    assert False

def test_save_board4():
    assert False

def test_save_board5():
    assert False

#test vector functions
def test_vector_distance1():
    first = Vector(2,2)
    second = Vector(3,3)
    assert vectorDistance(first, second) == 1

def test_vector_distance2():
    first = Vector(2,2)
    second = Vector(5,6)
    assert vectorDistance(first, second) != 1

def test_vector_distance3():
    first = Vector(2,2)
    second = Vector(4,4)
    assert vectorDistance(first, second) == 2

def test_vector_distance4():
    assert False

def test_vector_distance5():
    assert False

def test_makeUnitVector1():
    assert False

def test_makeUnitVector2():
    assert False

def test_makeUnitVector3():
    assert False

def test_makeUnitVector4():
    assert False

def test_makeUnitVector5():
    assert False

#test vector class
def test_vector_class1():
    try:
        vector = Vector(1,1)
    except NameError:
        pytest.fail("Vector class does not exist")

def test_vector_class2():
    assert False

def test_vector_class3():
    assert False

def test_vector_class4():
    assert False

def test_vector_class5():
    assert False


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

def test_board_variable_exists():
    try:
        board = Board
    except NameError:
        pytest.fail("Board variable does not exist")

#test if all required functions exist
def test_location2index_function_exists():
    try:
        location2index("a1")
    except NameError:
        pytest.fail("location2index function does not exist")

def test_index2location_function_exists():
    try:
        index2location(1,1)
    except NameError:
        pytest.fail("index2location function does not exist")

def test_is_piece_at_function_exists():
    try:
        is_piece_at(1,1, B1)
    except NameError:
        pytest.fail("is_piece_at function does not exist")

def test_piece_at_function_exists():
    try:
        piece_at(1,1, B1)
    except NameError:
        pytest.fail("piece_at function does not exist")

def test_is_check_function_exists():
    try:
        is_check(True, B1)
    except NameError:
        pytest.fail("is_check function does not exist")

def test_is_checkmate_function_exists():
    try:
        is_checkmate(True, B1)
    except NameError:
        pytest.fail("is_checkmate function does not exist")

def test_is_stalemate_function_exists():
    try:
        is_stalemate(True, B1)
    except NameError:
        pytest.fail("is_stalemate function does not exist")

def test_read_board_function_exists():
    try:
        read_board("board_examp.txt")
    except NameError:
        pytest.fail("read_board function does not exist")

def test_save_board_function_exists():
    try:
        save_board(save_board_test_filename, B1)
    except NameError:
        pytest.fail("save_board function does not exist")
    finally:
        cleanup()

def test_conf2unicode_function_exists():
    try:
        conf2unicode(B1)
    except NameError:
        pytest.fail("conf2unicode function does not exist")

#reference: this function uses code found in test_read_board1, with light modifications made by me. 
def compare_boards(B: tuple, B1: tuple):
    for piece in B[1]:  #we check if every piece in B is also present in B1; if not, the test will fail
        found1 = False
        for piece1 in B2[1]:
            if piece.pos_x == piece1.pos_x and piece.pos_y == piece1.pos_y and piece.side == piece1.side and type(piece) == type(piece1):
                found1 = True

    for piece1 in B2[1]: #we check if every piece in B1 is also present in B; if not, the test will fail
        found2 = False
        for piece in B1[1]:
            if piece.pos_x == piece1.pos_x and piece.pos_y == piece1.pos_y and piece.side == piece1.side and type(piece) == type(piece1):
                found2 = True
    
    return found1 and found2