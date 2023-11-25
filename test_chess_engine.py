import pytest
from test_helpers import *
import types
import os
from chess_puzzle import *
from test_reusable_data import *

class TestChessEngine:
    def test_checked_king1(self):
        assert checked_king(B3) == wk1

    def test_checked_king2(self):
        assert False

    def test_checked_king3(self):
        assert False

    def test_checked_king4(self):
        assert False

    def test_checked_king5(self):
        assert False

    def test_checked_by1(self):
        assert False

    def test_checked_by2(self):
        assert False

    def test_checked_by3(self):
        assert False

    def test_checked_by4(self):
        assert False

    def test_checked_by5(self):
        assert False

    def test_find_checking_position1(self):
        assert find_checking_position(B1, wq1) == None

    def test_find_checking_position2(self):
        assert find_checking_position(B2, bq1) == (bq1, 2, 4)

    def test_find_checking_position3(self):
        assert find_checking_position(B1, wk1) == (wk1, 2 ,4)

    def test_find_checking_position4(self):
        assert find_checking_position(B2, bq1) == (bq1, 2, 4)

    def test_find_checking_position5(self):
        assert find_checking_position(B1, bk1) == (bk1, 2, 4)

    def test_escape_check1(self):
        assert escape_check(B3) == (wk1, 4, 4)

    def test_escape_check2(self):
        assert escape_check(B4) != (bq1a, 1, 3)

    def test_escape_check3(self):
        assert escape_check(B5) != (bq1b, 2, 4)

    def test_escape_check4(self):
        assert escape_check(B6) != None

    def test_escape_check5(self):
        assert escape_check(B7) == (bk1d, 2, 4)

    def test_find_black_move1(self):
        assert False

    def test_find_black_move2(self):
        assert False

    def test_find_black_move3(self):
        assert False

    def test_find_black_move4(self):
        assert False

    def test_find_black_move5(self):
        assert False

    def test_main_loop_game_status1(self):
        assert False

    def test_main_loop_game_status2(self):
        assert False

    def test_main_loop_game_status3(self):
        assert False

    def test_main_loop_game_status4(self):
        assert False

    def test_main_loop_game_status5(self):
        assert False