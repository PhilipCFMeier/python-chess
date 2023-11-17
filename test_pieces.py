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
    print(wq1.all_allowed_moves(B1))
    assert wq1.all_allowed_moves(B1) == [(1, 2)]

def test_all_allowed_moves5():
    print(wq2.all_allowed_moves(B1))
    assert wq2.all_allowed_moves(B1) == [(1, 2)]