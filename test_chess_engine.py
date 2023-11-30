import unittest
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
        assert checked_king(B1) == None

    def test_checked_king3(self):
        assert checked_king(B2) == wk1

    def test_checked_king4(self):
        assert checked_king(B4) == bk1a

    def test_checked_king5(self):
        assert checked_king(B6) == bk1c

    def test_checked_by1(self):
         assert checked_by(True, B1) == None

    def test_checked_by2(self):
        assert checked_by(False, B1) == None

    def test_checked_by3(self):
        assert checked_by(True, B2) == bq1

    def test_checked_by4(self):
        assert checked_by(False, B6) == wq1c

    def test_checked_by_does(self):
        assert checked_by(True, B4) != bq1a

    class TestEscapeCheck:
        def test_if_valid_move_returns_expected_result(self):
            assert escape_check(B3) == [wk1, 4, 5]

        def test_if_no_allowed_moved_returns_none(self):
            assert escape_check(B4) == None

        def test_if_king_can_get_safety_returns_expected_result(self):
            assert escape_check(B5) == [bq1b, 2, 4]

        def test_if_opponent_can_be_blocked_move_is_(self):
            assert escape_check(B6) != None

        def test_if_out_of_options_returns_none(self):
            assert escape_check(B7) == None

    def test_find_black_move1(self):
        print(find_black_move(B1))
        assert find_black_move(B1) == [bq1, 4, 4]

    def test_find_black_move2(self):
        assert find_black_move(B8) == [bq8d, 4, 4]

    def test_find_black_move3(self):
        assert find_black_move(B3) == [bq1, 4, 4]

    def test_find_black_move4(self):
        assert find_black_move(B4) == [bk1a, 2, 4]

    def test_find_black_move5(self):
        assert find_black_move(B5) == [bk1b, 2, 4]

    def test_main_loop_game_status1(self):
        assert main_loop_game_status(B1) == False

    def test_main_loop_game_status2(self):
        assert main_loop_game_status(B6) == True

    def test_main_loop_game_status3(self):
        assert main_loop_game_status(B7) == False

    def test_main_loop_game_status4(self):
        assert main_loop_game_status(B5) == False

    def test_main_loop_game_status5(self):
        assert main_loop_game_status(B4) == False