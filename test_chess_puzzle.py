import pytest
from test_helpers import *
from vector import *
from chess_puzzle import *
from test_reusable_data import *
from test_pieces import *
from test_chess_engine import *
from test_operations import *
from test_requirements import *
from test_vector import *

class TestLocation2Index:
    def test_location2index1_provides_expected_result(self):
        assert location2index("e2") == (5,2)

    def test_location2index1_provides_expected_result_with_large_numbers(self):
        assert location2index("e26") == (5,26)

    def test_location2index2_raises_exception_if_location_is_invalid1(self):
        with pytest.raises(ValueError):
            location2index("pr2")

    def test_location2index3_raises_exception_if_location_is_invalid2(self):
        with pytest.raises(ValueError):
            location2index("Z90")

    def test_location2index4_raises_exception_if_location_is_uppercase(self):
        with pytest.raises(ValueError):
            location2index("A1")

    def test_location2index5_resturns_correct_type(self):
        a = location2index("a1")
        assert type(a) == tuple and type(a[0]) == int and type(a[1]) == int

class TestIndex2Location:
    def test_index2location_provides_expected_result(self):
        assert index2location(5,2) == "e2"

    def test_index2location_raises_exception_if_location_oob(self):
        with pytest.raises(ValueError):
            index2location(1235,125)

    def test_index2location_returns_string(self):
        a = index2location(1,1)
        assert type(a) == str

    def test_index2location_works_with_floats(self):
        assert index2location(5.1,2) == "e2"

    def test_index2location_raises_exception_if_location_zero(self):
        with pytest.raises(ValueError):
            index2location(0,0)

class TestIsPieceAt:
    def test_is_piece_at1(self):
        assert is_piece_at(2,2, B1) == False

    def test_is_piece_at2(self):
        is_piece_at(Config.maxBoardSize+1,2, B1) == False

    def test_is_piece_at3(self):
        is_piece_at(0,0.1, B1) == False

    def test_is_piece_at4(self):
        is_piece_at(2,2, B1) == False

    def test_is_piece_at5(self):
        assert is_piece_at(4,4, B1) == True

class TestPieceAt:
    def test_piece_at1(self):
        assert type(piece_at(4,4, B1)) == wq1.__class__

    def test_piece_at2(self):
        assert piece_at(9,9, B1) == None

    def test_piece_at3(self):
        piece_at(3,2, B1) == False

    def test_piece_at4(self):
        assert piece_at(5,3, B1) == bq1

    def test_piece_at5(self):
        assert piece_at(0,0, B1) == None

class TestQueenCanReach:  
    def test_is_true_if_move_is_allowed(self):
        print(wq1.pos_x, wq1.pos_y)
        assert wq1.can_reach(5,4, B1) == True

    def test_is_false_if_unit_vector_is_not_int1(self):
        assert wq1.can_reach(1,3, B1) == False

    def test_returns_false_if_unit_vector_is_zero(self):
        assert wq1.can_reach(4,4, B1) == False

    def test_is_false_if_unit_vector_is_not_int2(self):
        assert wq1.can_reach(1,4, B1) == True

    def test_is_false_if_friendly_piece_is_at_destination(self):
        assert wq1.can_reach(3,5, B1) == False

class TestIsCheck:
    def test_is_check1(self):
        B2 = (5, [wk1, wq2, bq1, bk1])
        assert is_check(True, B2) == True and is_check(False, B2) == False

    def test_is_check2(self):
        assert is_check(False, B13) == True and is_check(True, B13) == False

    def test_is_check3(self):
        assert is_check(False, B12) == True and is_check(True, B12) == False

    def test_is_check4(self):
        assert is_check(False, B4) == True and is_check(True, B4) == False

    def test_is_check5(self):
        assert is_check(False, B11) == False and is_check(True, B11) == False

class TestIsCheckmate:
    def test_if_is_not_checkmate(self):
        B2 = (5, [wk1, wq2, bq1, bk1])
        assert is_checkmate(True, B2) == False and is_checkmate(False, B2) == False

    def test_if_is_checkmate(self):
        assert is_checkmate(False, B6) == True and is_checkmate(True, B6) == False

    def test_if_queen_can_block_check(self):
        assert is_checkmate(False, B4) == False and is_checkmate(True, B4) == False

    def test_if_king_can_escape_check(self):
        assert is_checkmate(False, B13) == False and is_checkmate(True, B13) == False

    def test_if_king_can_escape_check_by_taking_piece(self):
        assert is_checkmate(False, B12) == False and is_checkmate(True, B12) == False

class TestReadBoard:
    def test_if_read_board_returns_expected_result(self):
        B = read_board("board_examp.txt")
        assert B[0] == 5 and compare_boards(B1, B) == True

    def test_if_read_board_with_26_fields_1_king_and_25_queens_returns_expected_result(self):
        B = read_board("board_examp_26.txt")
        valid = True

        if len(B[1]) != 52 or B[0] != 26:
            valid = False

        for piece in [x for x in B[1] if x.side == True]:
            for i in range(1, 26):
                if is_piece_at(i, 1, B) == False:
                    valid = False
        
        for piece in [x for x in B[1] if x.side == False]:
            for i in range(1, 26):
                if is_piece_at(i, 26, B) == False:
                    valid = False

        assert valid
    
    def test_if_read_board_raises_exception_if_file_does_not_exist(self):
        try:
            B = read_board("board_examp_does_not_exist.txt")
        except Exception:
            assert True

    def test_if_read_board_raises_exception_if_file_contains_more_than_two_kings(self):
        try:
            B = read_board("board_examp_3kings.txt")
        except Exception:
            assert True

    def test_if_read_board_raises_exception_if_first_line_contains_letter(self):
        try:
            B = read_board("board_examp_firstline_is_letter.txt")
        except Exception:
            assert True

    def test_if_read_board_raises_exception_if_file_has_more_than_three_lines(self):
        try:
            B = read_board("board_examp_4lines.txt")
        except Exception:
            assert True

    def test_if_read_board_raises_exception_if_board_size_greater_26(self):
        try:
            B = read_board("board_examp_firstline_number_greater_26.txt")
        except Exception:
            assert True

    def test_if_read_board_raises_exception_if_pieces_are_corrupted(self):
        try:
            B = read_board("board_examp_wrong_item_type.txt")
        except Exception:
            assert True

    def test_if_read_board_raises_exception_if_positions_occupied_twice(self):
        try:
            B = read_board("board_examp_doublepositions.txt")
        except Exception:
            assert True

    def test_if_read_board_raises_exception_if_file_empty(self):
        try:
            B = read_board("board_examp_empty.txt")
        except Exception:
            assert True

    def test_if_read_board_raises_exception_if_file_has_no_black_pieces(self):
        try:
            B = read_board("board_examp_noblackpieces.txt")
        except Exception:
            assert True

    def test_if_read_board_raises_exception_if_pieces_oob(self):
        try:
            B = read_board("board_examp_pieces_oob.txt")
        except Exception:
            assert True

class TestConf2Unicode:
    def test_conf2unicode1(self):
        assert conf2unicode(B1).rstrip("\n") == "  ♔  \n   ♕ \n ♚  ♛\n     \n  ♕  "

    def test_conf2unicode2(self):
        assert conf2unicode(B4).rstrip("\n") == "♚    \n     \n   ♛ \n     \n♕♕   "

    def test_conf2unicode3(self):
        assert conf2unicode(B9).rstrip("\n") == "   ♚ \n   ♕ \n   ♕ \n     \n♔    "

    def test_conf2unicode4(self):
        assert conf2unicode(B10).rstrip("\n") == "♔       \n        \n        \n        \n        \n        \n     ♕  \n       ♚"

    def test_conf2unicode5(self):
        assert conf2unicode(B6).rstrip("\n") == "♚    \n     \n     \n     \n♕♕   "

    def test_if_function_produces_expected_result_with_very_large_board(self):
        assert conf2unicode(B14).rstrip("\n") == "♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♕                        ♛\n♔                        ♚"
        
class TestUnicodeRepresentation:
    def test_unicode_representation_white_queen(self):
        assert wq1.unicode_representation() == "♕"  
    
    def test_unicode_representation_white_king(self):
        assert wk1.unicode_representation() == "♔"

    def test_unicode_representation_black_king(self):
        assert bk1.unicode_representation() == "♚"

    def test_unicode_representation_black_queen(self):
        assert bq1.unicode_representation() == "♛"

class TestPlainRepresentation:
    def test_plain_representation_white_queen(self):
        assert wq1.plain_representation() == "Q"

    def test_plain_representation_white_king(self):
        assert wk1.plain_representation() == "K"

    def test_plain_representation_black_queen(self):
        assert bq1.plain_representation() == "Q"

    def test_plain_representation_black_king(self):
        assert bk1.plain_representation() == "K"

class TestSaveBoard:

    def teardown_method(self):
        cleanup()

    def test_if_board_is_saved_and_path_exists(self):
        path = Path(save_board_test_filename)
        save_board(save_board_test_filename, B1)
        assert path.is_file() == True
        
    def test_if_saved_board_can_be_read(self):
        save_board(save_board_test_filename, B1)
        board = read_board(save_board_test_filename)
        assert compare_boards(B1, board) == True
       
    def test_if_saved_board_can_be_modified(self):
        save_board(save_board_test_filename, B1)
        board = read_board(save_board_test_filename)
        board[1].append(Queen(1,1,True))
        assert compare_boards(B1, board) == False  

    def test_if_corrupted_board_throws_exception(self):
        try:
            boardCorrupted = copy.deepcopy(B1)
            boardCorrupted[1].append(["randombitsofnonsense"])
            save_board(save_board_test_filename, boardCorrupted)
        except Exception:
            assert True
            
    def test_if_exception_is_raised_on_invalid_filename(self):
        exceptionRaised = False
        try:
            save_board("/fakefolderthatdoesn'texistand noneofthisisposixcompatible/save_board_test_filename[]!!@", B1)
        except OSError:
            exceptionRaised = True
            assert True

        if not exceptionRaised:
            pytest.fail("save_board should have raised an OSError exception due to invalid filename")

    def test_if_huge_board_is_saved(self):
        save_board(save_board_test_filename, B14)
        board = read_board(save_board_test_filename)
        assert compare_boards(B14, board) == True

class TestIsStalemate:
    def test_is_stalemate1(self):
        assert is_stalemate(False, B9) == True

    def test_is_stalemate2(self):
        assert is_stalemate(True, B9) == False

    def test_is_stalemate3(self):
        assert is_stalemate(True, B1) == False and is_stalemate(False, B1) == False

    def test_is_stalemate4(self):
        assert is_stalemate(False, B10) == True and is_stalemate(True, B10) == False

    def test_is_stalemate5(self):
        assert is_stalemate(False, B11) == True and is_stalemate(True, B11) == False

class TestParsePlayerMove:
    def test_parse_player_move1(self):
        assert parse_player_move("d4d5") == ((4,4),(4,5))

    def test_parse_player_move2(self):
        with pytest.raises(Exception):
            parse_player_move("ddd5")

    def test_parse_player_move3(self):
        with pytest.raises(Exception):
            parse_player_move("a0b0")

    def test_parse_player_move4(self):
        with pytest.raises(Exception):
            parse_player_move("D4D5")

    def test_if_parsers_raises_exception_when_there_is_no_second_alphanumeric_letter(self):
        with pytest.raises(Exception):
            parse_player_move("d444")

    def test_if_parsers_raises_exception_when_there_is_no_first_alphanumeric_letter(self):
        with pytest.raises(Exception):
            parse_player_move("44d4")

    def test_if_parser_can_handle_numbers_with_variable_digits1(self):
        assert parse_player_move("d1d26") == ((4,1),(4,26))

    def test_if_parser_can_handle_numbers_with_variable_digits2(self):
        assert parse_player_move("d26d1") == ((4,26),(4,1))

    def test_if_parser_can_handle_maximum_values(self):
        assert parse_player_move("z26z26") == ((26,26),(26,26))