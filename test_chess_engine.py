import pytest
from test_helpers import *
import types
import os
from chess_engine import *
from test_reusable_data import *

def test_checked_king1():
    assert checked_king(B3) == wk1

def test_find_checking_position1():
    assert find_checking_position(B1, wq1) == None

def test_find_checking_position2():
    assert find_checking_position(B2, bq1) == (bq1, 1, 3)

def test_find_checking_position3():
    assert find_checking_position(B1, wk1) == (wk1, 2 ,4)

def test_find_checking_position4():
    assert find_checking_position(B2, bq1) == (bq1, 2, 4)

def test_find_checking_position5():
    assert find_checking_position(B1, bk1) == (bk1, 2, 4)

def test_escape_check1():
    assert escape_check(B3) == (wk1, 2, 4)

def test_escape_check2():
    assert escape_check(B1) != (wk1, 4, 4)

def test_escape_check3():
    assert escape_check(B1) != (wk1, 2, 4)

def test_escape_check4():
    assert escape_check(B1) != (wk1, 2, 5)

def test_escape_check5():
    assert escape_check(B1) != (wk1, 3, 4)