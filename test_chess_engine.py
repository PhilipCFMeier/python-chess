import pytest
from test_helpers import *
import types
import os
from chess_puzzle import *
from test_reusable_data import *

def test_find_checking_position1():
    assert find_checking_position(B1, wq1) == (wq1, 4, 3)

def test_find_checking_position2():
    assert find_checking_position(B1, wq2) == (wq2, 3, 2)

def test_find_checking_position3():
    assert find_checking_position(B1, wk1) == None

def test_find_checking_position4():
    assert find_checking_position(B1, bq1) == (bq1, 4, 2)

def test_find_checking_position5():
    assert find_checking_position(B1, bk1) == None

def test_escape_check1():
    assert escape_check(B1) == (wk1, 4, 5)

def test_escape_check2():
    assert escape_check(B1) != (wk1, 4, 4)

def test_escape_check3():
    assert escape_check(B1) != (wk1, 2, 4)

def test_escape_check4():
    assert escape_check(B1) != (wk1, 2, 5)

def test_escape_check5():
    assert escape_check(B1) != (wk1, 3, 4)