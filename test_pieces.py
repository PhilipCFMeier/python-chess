import pytest
from test_helpers import *
import types
import os
from chess_puzzle import *
from test_reusable_data import *

class TestPieceClass:
    class TestAllAllowedMoves:
        def test_king_can_only_move_one_field1(self):
            assert wk1.all_allowed_moves(B1) == {(2, 5), (4, 5)}

        def test_king_can_only_move_one_field2(self):
            assert wk1.all_allowed_moves(B1) != {(5, 4), (2, 5), (2, 4), (4, 5)}

        def test_test_queen_cannot_jump_over_other_piece(self):
            assert (2,1) not in wq1c.all_allowed_moves(B6) 

        def test_test_king_cannot_occupy_position_already_occupied_by_other_own_piece(self):
            assert (4,4) not in wk8b.all_allowed_moves(B8) 

        def test_only_one_pseudo_legal_move_left(self):
            assert bk1c.all_allowed_moves(B6) == set()

        def test_queen_allowed_moves_includes_diagonal_and_distances_greater_one(self):
            expected = {(1, 3), (2, 4), (3, 1), (3, 3), (3, 5), (4, 2), (4, 3), (5, 1), (5, 2)}
            allowed = bq1.all_allowed_moves(B1)
            assert compareTupleList(allowed, expected) == True

    class TestEquality:
        def test_piece_equality_same_piece_is_equal(self):
            assert wq1 == wq1

        def test_piece_different_pieces_are_not_equal(self):
            assert wq1 != wq2

        def test_piece_equality_king_does_not_equal_queen(self):
            king = King(1,1,True)
            queen = Queen(1,1,True)
            assert king != queen

        def test_piece_equality_does_not_equal_none(self):
            assert not wq1 == None 

        def test_piece_equality_white_does_not_equal_black(self):
            kw = King(1,1,True)
            kb = King(1,1,False)
            assert not kw == kb  

    class TestVectorMovement:
        def test_is_move_diagonal1(self):
            assert wq1.is_move_diagonal(4,5) == False

        def test_is_move_diagonal2(self):
            assert wq1.is_move_diagonal(5,5) == True

        def test_is_move_diagonal3(self):
            assert wq1.is_move_diagonal(3,3) == True

        def test_is_move_diagonal4(self):
            assert wk8b.is_move_diagonal(3,3) == False

        def test_is_move_diagonal5(self):
            assert wk8b.is_move_diagonal(5,3) == False

        def test_is_move_anti_diagonal1(self):
            assert wq1.is_move_anti_diagonal(4,5) == False

        def test_is_move_anti_diagonal2(self):
            assert wq1.is_move_anti_diagonal(5,5) == True

        def test_is_move_anti_diagonal3(self):
            assert wq1.is_move_anti_diagonal(3,3) == True

        def test_is_move_anti_diagonal4(self):
            assert wq1.is_move_anti_diagonal(3,5) == False

        def test_is_move_anti_diagonal5(self):
            assert wk8b.is_move_anti_diagonal(3,3) == False

        def test_is_move_straight1(self):
            assert wq1.is_move_straight(4,5) == True    

        def test_is_move_straight2(self):
            assert wq1.is_move_straight(5,5) == False   

        def test_is_move_straight3(self):
            assert wq1.is_move_straight(3,3) == False   

        def test_is_move_straight4(self):
            assert wk8b.is_move_straight(3,3) == True   

        def test_is_move_straight5(self):
            assert wk8b.is_move_straight(5,3) == False   

    class TestRemovePieceAtPosition:
        def test_remove_piece_at_position1(self):
            newBoard = copy.deepcopy(B7)
            assert wq1b.remove_piece_at_position(4, 4, newBoard) == (5, [wq1d, wq2d, bk1d])

        def test_remove_piece_at_position2(self):
            newBoard = copy.deepcopy(B7)
            assert wq1b.remove_piece_at_position(5, 5, newBoard) == (5, [wq1d, wq2d, bk1d])

        def test_remove_piece_at_position3(self):
            newBoard = copy.deepcopy(B7)
            assert wq1b.remove_piece_at_position(1, 5, newBoard) == (5, [wq1d, wq2d])   

        def test_remove_piece_at_position4(self):
            newBoard = copy.deepcopy(B7)
            assert bk1d.remove_piece_at_position(1, 1, newBoard) == (5, [wq2d, bk1d])   

        def test_remove_piece_at_position5(self):
            newBoard = copy.deepcopy(B7)
            assert wq2d.remove_piece_at_position(1, 5, newBoard) == (5, [wq1d, wq2d]) 

    class TestFindPieceToTake:
        def test_find_piece_to_take1(self):
            a = wq2d.find_piece_to_take(B7)
            assert a == bk1d       

        def test_find_piece_to_take2(self):
            a = wq2d.find_piece_to_take(B7)
            assert a != wq2d

        def test_find_piece_to_take3(self):
            a = wq2d.find_piece_to_take(B7)
            assert a != wq1

        def test_find_piece_to_take4(self):
            assert wq1c.find_piece_to_take(B6) == bk1c

        def test_find_piece_to_take5(self):
            assert bq1b.find_piece_to_take(B5) == None

    class TestRepresentation:
        def test_plain_representation_king(self):
            assert wk1.plain_representation() == "K"

        def test_plain_representation_queen(self):
            assert wq2d.plain_representation() == "Q"

        def test_str_white_king(self):
            assert str(wk1) == "K:♔:pos_x=3:pos_y=5:side=True"

        def test_str_white_queen(self):
            assert str(wq2d) == "Q:♕:pos_x=5:pos_y=5:side=True"

        def test_str_black_king(self):
            assert str(bk1) == "K:\u265A:pos_x=2:pos_y=3:side=False"

        def test_str_black_queen(self):
            assert str(bq1) == "Q:\u265B:pos_x=5:pos_y=3:side=False"

        def test_unicode_representation_white_king(self):
            assert wk1.unicode_representation() == "♔"

        def test_unicode_representation_white_queen(self):
            assert wq2d.unicode_representation() == "♕"

        def test_unicode_representation_black_king(self):
            assert bk1.unicode_representation() == "♚"

        def test_unicode_representation_black_queen(self):
            assert bq1.unicode_representation() == "♛"

    class TestFindCheckingPosition:
        def test_find_checking_position1(self):
            assert wq1.find_checking_position(B1) == None

        def test_find_checking_position2(self):
            assert bq1.find_checking_position(B2) == (4, 4)

        def test_find_checking_position3(self):
            assert wk1.find_checking_position(B1) == None

        def test_find_checking_position4(self):
            assert wq2a.find_checking_position(B4) == None

        def test_find_checking_position5(self):
            assert bq8d.find_checking_position(B8) == (4, 4)

class TestKingCanMoveTo:
    def test_if_move_to_position_occupied_by_own_piece_returns_false(self):
        assert wk8b.can_move_to(4,4, B8) == False

    def test_if_move_to_position_occupied_by_enemy_piece_returns_true(self):
        newKing = copy.deepcopy(wk8b)
        newKing.pos_x = 5
        newKing.pos_y = 4
        newBoard = copy.deepcopy(B8)
        newBoard[1].remove(wk8b)
        newBoard[1].append(newKing)
        assert newKing.can_move_to(5,3, newBoard) == True

    def test_if_move_to_empty_position_returns_true(self):
        assert wk8b.can_move_to(4,5, B8) == True

    def test_if_oob_move_returns_false(self):
         assert wk8b.can_move_to(3,6, B8) == False

    def test_if_move_resulting_in_check_returns_false(self):
        newKing = copy.deepcopy(wk8b)
        newBoard = newKing.move_to(4,5, copy.deepcopy(B8))
        
        assert newKing.can_move_to(5,5, newBoard) == False
    
    def test_can_move_to4(self):
        assert bk1c.can_move_to(1,4, B6) == False

    def test_can_move_to5(self):
        assert bk1c.can_move_to(2,4, B6) == False

class TestQueenCanMoveTo:
    def test_if_move_to_position_occupied_by_own_piece_returns_false(self):
        assert wq8a.can_move_to(4,4, B8) == False

    def test_if_move_to_position_occupied_by_enemy_piece_returns_true(self):
        newQueen = copy.deepcopy(wq8a)
        newQueen.pos_x = 5
        newQueen.pos_y = 4
        newBoard = copy.deepcopy(B8)
        newBoard[1].remove(wq8a)
        newBoard[1].append(newQueen)
        assert newQueen.can_move_to(5,3, newBoard) == True

    def test_if_move_to_empty_position_returns_true(self):
        assert wq1d.can_move_to(1,2, B7) == True

    def test_if_oob_move_returns_false(self):
         assert wq8a.can_move_to(3,6, B8) == False

    def test_if_move_resulting_in_check_returns_false(self):
        newQueen = copy.deepcopy(wq8a)
        newBoard = newQueen.move_to(4,5, copy.deepcopy(B8))
        
        assert newQueen.can_move_to(5,5, newBoard) == False

    def test_can_move_to1(self):
        assert wq1.can_move_to(5,4, B1) == False

    def test_can_move_to2(self):
        assert wq1.can_move_to(1,3, B1) == False

    def test_can_move_to3(self):
        assert wq1.can_move_to(4,4, B1) == False

class TestQueenCanReach:
    def test_if_queen_can_reach_diagonal_field(self):
        assert wq1.can_reach(4,5, B1) == True

    def test_if_queen_can_reach_horizomntal_straight_field(self):
        assert wq1.can_reach(4,3, B1) == True

    def test_if_queen_can_reach_anti_diagonal_field(self):
        assert wq1.can_reach(3,3, B1) == True

    def test_if_queen_can_reach_vertical_straight_field(self):
        assert wq1.can_reach(5,4, B1) == True

    def test_if_queen_cannot_reach_field_oob_upper(self):
        assert wq1.can_reach(6,4, B1) == False

    def test_if_queen_cannot_reach_field_oob_lower(self):
        assert wq1.can_reach(0,4, B1) == False

    def test_if_queen_cannot_reach_field_blocked_by_own_piece(self):
        assert wq1.can_reach(3,5, B1) == False
        

class TestKingCanReach:

    queen = Queen(5,6,True)
    king = King(5,1,True)
    king_upper = King(6,6,True)

    Board = (6, [queen, king, king_upper])

    def test_if_king_can_reach_diagonal_field(self):
        assert self.king.can_reach(4,2, self.Board) == True

    def test_if_king_can_reach_horizontal_straight_field(self):
        assert self.king.can_reach(5,2, self.Board) == True

    def test_if_king_can_reach_anti_diagonal_field(self):
        assert self.king.can_reach(6,2, self.Board) == True

    def test_if_king_can_reach_vertical_straight_field(self):
        assert self.king.can_reach(4,1, self.Board) == True

    def test_if_king_cannot_reach_field_oob_upper(self):
        assert self.king_upper.can_reach(6,7, self.Board) == False

    def test_if_king_cannot_reach_field_oob_lower(self):
        assert self.king.can_reach(5,0, self.Board) == False

    def test_if_king_cannot_reach_field_blocked_by_own_piece(self):
        assert self.king.can_reach(5,6, self.Board) == False

class TestQueenMoveTo:

    queen = Queen(5,5,True)
    king = King(5,1,True)

    Board = (5, [queen, king])

    def test_if_move_returns_new_board1(self):
        newBoard = self.queen.move_to(4,5, self.Board)
        expectedBoard = (5, [Queen(4,5,True), self.king])
        assert compare_boards(newBoard, expectedBoard) == True

    def test_if_move_returns_new_board2(self):
        newBoard = self.queen.move_to(5,1, self.Board)
        expectedBoard = (5, [Queen(5,1,True), self.king])
        assert compare_boards(newBoard, expectedBoard) == True

    def test_if_move_returns_new_board3(self):
        newBoard = self.queen.move_to(1,5, self.Board)
        expectedBoard = (5, [Queen(1,5,True), self.king])
        assert compare_boards(newBoard, expectedBoard) == True

    def test_if_move_returns_new_board4(self):
        newBoard = self.queen.move_to(1,1, self.Board)
        expectedBoard = (5, [Queen(1,1,True), self.king])
        assert compare_boards(newBoard, expectedBoard) == True

    def test_if_oob_move_raises_exception(self):
        with pytest.raises(Exception):
            self.queen.move_to(6,4, self.Board)

class TestKingMoveTo:

    queen = Queen(5,5,True)
    king = King(5,1,True)

    Board = (5, [queen, king])

    def test_if_move_returns_new_board1(self):
        newBoard = self.king.move_to(1,1, self.Board)
        expectedBoard = (5, [self.queen, King(1,1,True)])
        assert compare_boards(newBoard, expectedBoard) == True

    def test_if_move_returns_new_board2(self):
        newBoard = self.king.move_to(2,2, self.Board)
        expectedBoard = (5, [self.queen, King(2,2,True)])
        assert compare_boards(newBoard, expectedBoard) == True

    def test_if_move_returns_new_board3(self):
        newBoard = self.king.move_to(4,4, self.Board)
        expectedBoard = (5, [self.queen, King(4,4,True)])
        assert compare_boards(newBoard, expectedBoard) == True

    def test_if_move_returns_new_board4(self):
        newBoard = self.king.move_to(1,4, self.Board)
        expectedBoard = (5, [self.queen, King(1,4,True)])
        assert compare_boards(newBoard, expectedBoard) == True

    def test_if_oob_move_raises_exception(self):
        with pytest.raises(Exception):
            bk13b.move_to(6,2, self.Board)
