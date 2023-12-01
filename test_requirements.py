from unittest import mock
import pytest
from test_helpers import *
from chess_puzzle import *
from test_reusable_data import *
import os

class TestRequiredComponentsExist:
    def test_queen_class_exists(self):
        try: 
            queen = Queen(1,1,True)
        except NameError:
            pytest.fail("Queen class does not exist")

    def test_queen_can_reach_function_exists(self):
        '''
        Refernce: https://bobbyhadz.com/blog/python-check-if-object-has-method
        '''
        assert callable(getattr(Queen(1,1,True), 'can_reach', None)) == True

    def test_queen_can_move_to_function_exists(self):
        '''
        Refernce: https://bobbyhadz.com/blog/python-check-if-object-has-method
        '''
        assert callable(getattr(Queen(1,1,True), 'can_move_to', None)) == True

    def test_queen_move_to_function_exists(self):
        '''
        Refernce: https://bobbyhadz.com/blog/python-check-if-object-has-method
        '''
        assert callable(getattr(Queen(1,1,True), 'move_to', None)) == True

    def test_king_class_exists(self):
        try:
            king = King(1,1,True)
        except NameError:
            pytest.fail("King class does not exist")

    def test_king_can_reach_function_exists(self):
        '''
        Refernce: https://bobbyhadz.com/blog/python-check-if-object-has-method
        '''
        assert callable(getattr(King(1,1,True), 'can_reach', None)) == True

    def test_king_can_move_to_function_exists(self):
        '''
        Refernce: https://bobbyhadz.com/blog/python-check-if-object-has-method
        '''
        assert callable(getattr(King(1,1,True), 'can_move_to', None)) == True

    def test_king_move_to_function_exists(self):
        '''
        Refernce: https://bobbyhadz.com/blog/python-check-if-object-has-method
        '''
        assert callable(getattr(King(1,1,True), 'move_to', None)) == True

    def test_piece_class_exists(self):
        try:
            piece = Piece(1,1,True)
        except NameError:
            pytest.fail("Piece class does not exist")

    def test_piecepos_x_exists(self):
        '''
        Refernce: https://bobbyhadz.com/blog/python-check-if-object-has-method
        '''
        assert getattr(Piece(1,1,True), 'pos_x', None) == True

    def test_piecepos_y_exists(self):
        '''
        Refernce: https://bobbyhadz.com/blog/python-check-if-object-has-method
        '''
        assert getattr(Piece(1,1,True), 'pos_y', None) == True

    def test_side_exists(self):
        '''
        Refernce: https://bobbyhadz.com/blog/python-check-if-object-has-method
        '''
        assert getattr(Piece(1,1,True), 'side', None) == True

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
