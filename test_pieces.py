import pytest
from test_helpers import *
import types
import os
from chess_puzzle import *
from test_reusable_data import *

def test_all_allowed_moves1():
    assert wk1.all_allowed_moves(B1) == [(2, 4), (2, 5), (3, 4), (4, 5)]

def test_all_allowed_moves2():
    assert wk1.all_allowed_moves(B1) != [(5, 4), (2, 5), (2, 4), (4, 5)]

def test_all_allowed_moves3():
    print(bk1.all_allowed_moves(B1))
    assert bk1.all_allowed_moves(B1) == [(1, 2), (1, 3), (1, 4), (2, 2), (2, 4), (3, 2), (3, 3), (3, 4)]

def test_all_allowed_moves4():
    assert wq1.all_allowed_moves(B1) == [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (4, 5), (5, 4), (4, 3), (4, 2), (4, 1), (4, 0), (3, 3), (2, 2), (1, 1), (0, 0), (5, 5), (6, 6), (7, 7), (5, 3), (6, 2), (7, 1), (3, 5), (2, 6), (1, 7)]

def test_all_allowed_moves5():
    assert wq2.all_allowed_moves(B1) == [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (3, 0), (2, 0), (1, 0), (0, 0), (5, 1), (6, 1), (7, 1), (3, 2), (2, 3), (1, 4), (0, 5), (5, 0), (6, 0), (7, 0), (4, 2), (5, 3), (6, 4), (7, 5), (4, 0), (5, 0), (6, 0), (7, 0), (4, 3), (5, 2), (6, 1), (7, 0)]