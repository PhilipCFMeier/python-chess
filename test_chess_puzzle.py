import pytest
from test_helpers import *
import types
import os
from  vector import *
from chess_puzzle import *
from test_reusable_data import *

def test_location2index1():
    assert location2index("e2") == (5,2)

def test_location2index2():
    with pytest.raises(ValueError):
        location2index("pr2")

def test_location2index3():
    with pytest.raises(ValueError):
        location2index("Z90")

def test_location2index4():
    with pytest.raises(ValueError):
        location2index("A1")

def test_location2index5():
    a = location2index("a1")
    assert type(a) == tuple and type(a[0]) == int and type(a[1]) == int

def test_index2location1():
    assert index2location(5,2) == "e2"

def test_index2location2():
    with pytest.raises(ValueError):
        index2location(1235,125)

def test_index2location3():
    a = index2location(1,1)
    assert type(a) == str

def test_index2location4():
    with pytest.raises(TypeError):
        assert index2location(5.1,2)

def test_index2location5():
    with pytest.raises(ValueError):
        index2location(0,0)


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

def test_is_piece_at2():
    is_piece_at(Config.maxBoardSize+1,2, B1) == False

def test_is_piece_at3():
    is_piece_at(0,0.1, B1) == False

def test_is_piece_at4():
    is_piece_at(2,2, B1) == False

def test_is_piece_at5():
    assert is_piece_at(4,4, B1) == True

def test_piece_at1():
    assert type(piece_at(4,4, B1)) == wq1.__class__

def test_piece_at2():
    assert piece_at(9,9, B1) == None

def test_piece_at3():
    piece_at(3,2, B1) == False

def test_piece_at4():
    assert piece_at(5,3, B1) == bq1

def test_piece_at5():
    assert piece_at(0,0, B1) == None

class TestQueenCanReach:  
    def test_is_true_if_move_is_allowed(self):
        print(wq1.pos_x, wq1.pos_y)
        assert wq1.can_reach(5,4, B1) == True

    def test_is_false_if_unit_vector_is_not_int1(self):
        assert wq1.can_reach(1,3, B1) == False

    def test_returns_false_if_unit_vector_is_zero(self):
        assert wq1.can_reach(4,4, B1) == False

    def test_is_false_if_unit_vector_is_not_int2(self):
        assert wq1.can_reach(1,4, B1) == True

    def test_is_false_if_friendly_piece_is_at_destination(self):
        assert wq1.can_reach(3,5, B1) == False

def test_can_move_to1():
    assert wq1.can_move_to(5,4, B1) == False

def test_can_move_to2():
    assert wq1.can_move_to(1,3, B1) == False

def test_can_move_to3():
    assert wq1.can_move_to(4,4, B1) == False

def test_can_move_to4():
    assert bk1c.can_move_to(1,4, B6) == False

def test_can_move_to5():
    assert bk1c.can_move_to(2,4, B6) == False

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

def test_if_piece_is_taken_from_board():
    newPiece = copy.deepcopy(wq8a)
    newBoard = newPiece.move_to(5,3, copy.deepcopy(B8))
    expectedBoard = (5, [Queen(pos_X=5, pos_Y=3, side_=True), wk8b, wq8c, bk8e])
    assert compare_boards(newBoard, expectedBoard) == True

def test_move_to3():
    assert False

def test_if_move_is_prohibited_if_move_would_be_oob():
     with pytest.raises(Exception):
        newPiece = copy.deepcopy(wq8a)
        newBoard = newPiece.move_to(B8[0]+1,B8[0]+1, copy.deepcopy(B8))

def test_move_to5():
    assert False

def test_is_check1():
    B2 = (5, [wk1, wq2, bq1, bk1])
    assert is_check(True, B2) == True and is_check(False, B2) == False

def test_is_check2():
    assert is_check(False, B13) == True and is_check(True, B13) == False

def test_is_check3():
    assert is_check(False, B12) == True and is_check(True, B12) == False

def test_is_check4():
    assert is_check(False, B4) == True and is_check(True, B4) == False

def test_is_check5():
    assert is_check(False, B11) == False and is_check(True, B11) == False

class TestIsCheckmate:
    def test_if_is_not_checkmate(self):
        B2 = (5, [wk1, wq2, bq1, bk1])
        assert is_checkmate(True, B2) == False and is_checkmate(False, B2) == False

    def test_if_is_checkmate(self):
        assert is_checkmate(False, B6) == True and is_checkmate(True, B6) == False

    def test_if_queen_can_block_check(self):
        assert is_checkmate(False, B4) == False and is_checkmate(True, B4) == False

    def test_if_king_can_escape_check(self):
        assert is_checkmate(False, B13) == False and is_checkmate(True, B13) == False

    def test_if_king_can_escape_check_by_taking_piece(self):
        assert is_checkmate(False, B12) == False and is_checkmate(True, B12) == False

def test_read_board1():
    B = read_board("board_examp.txt")
    assert B[0] == 5
    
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

def test_read_board2():
    try:
        B = read_board("board_examp_does_not_exist.txt")
    except Exception:
        assert True

def test_read_board3():
    try:
        B = read_board("board_examp_3kings.txt")
    except Exception:
        assert True

def test_read_board4():
    try:
        B = read_board("board_examp_firstline_is_letter.txt")
    except Exception:
        assert True

def test_read_board5():
    try:
        B = read_board("board_examp_4lines.txt")
    except Exception:
        assert True

def test_read_board6():
    try:
        B = read_board("board_examp_firstline_number_greater_26.txt")
    except Exception:
        assert True

def test_read_board7():
    try:
        B = read_board("board_examp_wrong_item_type.txt")
    except Exception:
        assert True

def test_read_board8():
    try:
        B = read_board("board_examp_doublepositions.txt")
    except Exception:
        assert True

def test_conf2unicode1():
    assert conf2unicode(B1).rstrip("\n") == "  ♔  \n   ♕ \n ♚  ♛\n     \n  ♕  "

def test_conf2unicode2():
    assert conf2unicode(B4).rstrip("\n") == "♚    \n     \n   ♛ \n♕    \n♕    "

def test_conf2unicode3():
    assert conf2unicode(B9).rstrip("\n") == "   ♚ \n   ♕ \n   ♕ \n     \n♔    "

def test_conf2unicode4():
    print(conf2unicode(B10))
    assert conf2unicode(B10).rstrip("\n") == "♔       \n        \n        \n        \n        \n        \n     ♕  \n       ♚"

def test_conf2unicode5():
    assert conf2unicode(B6).rstrip("\n") == "♚    \n     \n     \n     \n♕♕   "

def test_unicode_representation_white_queen():
    assert wq1.unicode_representation() == "♕"  
    
def test_unicode_representation_white_king():
    assert wk1.unicode_representation() == "♔"

def test_unicode_representation_black_king():
    assert bk1.unicode_representation() == "♚"

def test_unicode_representation_black_queen():
    assert bq1.unicode_representation() == "♛"

def test_plain_representation_white_queen():
    assert wq1.plain_representation() == "Q"

def test_plain_representation_white_king():
    assert wk1.plain_representation() == "K"

def test_plain_representation_black_queen():
    assert bq1.plain_representation() == "Q"

def test_plain_representation_black_king():
    assert bk1.plain_representation() == "K"

#test save_board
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
    path = Path(save_board_test_filename)
    save_board(save_board_test_filename, B1)
    board = read_board(save_board_test_filename)
    board[1].append(Queen(1,1,True))
    assert compare_boards(B1, board) == False
    cleanup()

def test_save_board4():
    path = Path(save_board_test_filename)
    save_board(save_board_test_filename, B1)
    board = read_board(save_board_test_filename)
    board2 = copy.deepcopy(board)
    board2[1].append(Queen(1,1,True))
    assert compare_boards(B1, board2) == False
    cleanup()

def test_save_board5():
    exceptionRaised = False
    try:
        save_board("/fakefolderthatdoesn'texistand noneofthisisposixcompatible/save_board_test_filename[]!!@", B1)
    except OSError:
        exceptionRaised = True
        assert True

    if not exceptionRaised:
        pytest.fail("save_board should have raised an OSError exception due to invalid filename")

def test_is_stalemate1():
    assert is_stalemate(False, B9) == True

def test_is_stalemate2():
    assert is_stalemate(True, B9) == False

def test_is_stalemate3():
    assert is_stalemate(True, B1) == False and is_stalemate(False, B1) == False

def test_is_stalemate4():
    assert is_stalemate(False, B10) == True and is_stalemate(True, B10) == False

def test_is_stalemate5():
    assert is_stalemate(False, B11) == True and is_stalemate(True, B11) == False

def test_parse_player_move1():
    assert parse_player_move("d4d5") == ((4,4),(4,5))

def test_parse_player_move2():
    with pytest.raises(Exception):
        parse_player_move("ddd5")

def test_parse_player_move3():
    with pytest.raises(Exception):
        parse_player_move("a0b0")

def test_parse_player_move4():
    with pytest.raises(Exception):
        parse_player_move("D4D5")

def test_parse_player_move5():
    with pytest.raises(Exception):
        parse_player_move("44d4")