import pytest
from test_helpers import *
import types
import os
from chess_puzzle import *
from test_reusable_data import *

def test_all_allowed_moves1():
    assert wk1.all_allowed_moves(B1) == [(2, 4), (2, 5), (3, 4), (4, 5)]

def test_all_allowed_moves2():
    assert wk1.all_allowed_moves(B1) == [(2, 4), (2, 5), (3, 4), (4, 5)]