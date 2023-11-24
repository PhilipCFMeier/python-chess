import pytest
import types
from test_helpers import *
import os
from chess_puzzle import *

#requirements tests
#test if all required classes exist

wq1 = Queen(4,4,True)
wk1 = King(3,5,True)
wq2 = Queen(3,1,True)

bq1 = Queen(5,3,False)
bk1 = King(2,3,False)

B1 = (5, [wq1, wk1, wq2, bq1, bk1])

class TestRequiredComponentsExist:
    def test_queen_class_exists(self):
        try: 
            queen = Queen(1,1,True)
        except NameError:
            pytest.fail("Queen class does not exist")

    def test_king_class_exists(self):
        try:
            king = King(1,1,True)
        except NameError:
            pytest.fail("King class does not exist")

    def test_piece_class_exists(self):
        try:
            piece = Piece(1,1,True)
        except NameError:
            pytest.fail("Piece class does not exist")

    #test if all required functions exist
    def test_location2index_function_exists(self):
        try:
            location2index("a1")
        except NameError:
            pytest.fail("location2index function does not exist")

    def test_index2location_function_exists(self):
        try:
            index2location(1,1)
        except NameError:
            pytest.fail("index2location function does not exist")

    def test_is_piece_at_function_exists(self):
        try:
            is_piece_at(1,1, B1)
        except NameError:
            pytest.fail("is_piece_at function does not exist")

    def test_piece_at_function_exists(self):
        try:
            piece_at(1,1, B1)
        except NameError:
            pytest.fail("piece_at function does not exist")

    def test_is_check_function_exists(self):
        try:
            is_check(True, B1)
        except NameError:
            pytest.fail("is_check function does not exist")

    def test_is_checkmate_function_exists(self):
        try:
            is_checkmate(True, B1)
        except NameError:
            pytest.fail("is_checkmate function does not exist")

    def test_is_stalemate_function_exists(self):
        try:
            is_stalemate(True, B1)
        except NameError:
            pytest.fail("is_stalemate function does not exist")

    def test_read_board_function_exists(self):
        try:
            read_board("board_examp.txt")
        except NameError:
            pytest.fail("read_board function does not exist")

    def test_save_board_function_exists(self):
        try:
            save_board(save_board_test_filename, B1)
        except NameError:
            pytest.fail("save_board function does not exist")
        finally:
            cleanup()

    def test_conf2unicode_function_exists(self):
        try:
            conf2unicode(B1)
        except NameError:
            pytest.fail("conf2unicode function does not exist")

    def test_board_variable_exists(self):
        try:
            board = Board
        except NameError:
            pytest.fail("Board variable does not exist")