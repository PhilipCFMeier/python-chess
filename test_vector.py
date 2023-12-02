import pytest
from  vector import *

#test vector functions
class TestVectorDistance:
    def test_if_diagnoal_move_gives_expected_result(self):
        first = Vector(2,2)
        second = Vector(3,3)
        assert vectorDistance(first, second) == 1

    def test_if_move_to_non_neighoring_fields_gives__vector_with_length_greater_one(self):
        first = Vector(2,2)
        second = Vector(5,5)
        assert vectorDistance(first, second) != 1

    def test_if_diagnoal_move_over_two_fields_gives_result_two(self):
        first = Vector(2,2)
        second = Vector(4,4)
        assert vectorDistance(first, second) == 2

    def test_if_distance_between_vectors_with_same_values_gives_result_zero(self):
        first = Vector(2,2)
        second = Vector(2,2)
        assert vectorDistance(first, second) == 0

    def test_if_horizontal_move_over_two_fields_gives_expected_result(self):
        first = Vector(2,2)
        second = Vector(2,5)
        assert vectorDistance(first, second) == 3

    def test_if_horizontal_move_over_maximum_fields_gives_expected_result(self):
        first = Vector(1,1)
        second = Vector(1,26)
        assert vectorDistance(first, second) == 25

    def test_if_vertical_move_over_maximum_fields_gives_expected_result(self):
        first = Vector(1,1)
        second = Vector(26,1)
        assert vectorDistance(first, second) == 25

    def test_if_diagnoal_move_over_maximum_fields_gives_expected_result(self):
        first = Vector(1,1)
        second = Vector(26,26)
        assert vectorDistance(first, second) == 25

    def test_if_diagnoal_move_over_maximum_fields_reverse_gives_expected_result(self):
        first = Vector(26,26)
        second = Vector(1,1)
        assert vectorDistance(first, second) == 25

class TestUnitVectorFunction:
    def test_if_diagnoal_move_gives_expected_result(self):
        assert makeUnitVector(Vector(2,2), Vector(3,3)) == Vector(1,1)

    def test_if_horizontal_move_gives_expected_result(self):
        a = makeUnitVector(Vector(2,2), Vector(2,5))
        assert makeUnitVector(Vector(2,2), Vector(2,5)) == Vector(0,1)

    def test_if_distance_between_vectors_with_same_values_gives_zero_vector(self):
        assert makeUnitVector(Vector(2,2), Vector(2,2)) == Vector(0,0)

    def test_if_move_to_non_neighoring_fields_gives__vector_with_length_one(self):
        assert makeUnitVector(Vector(2,2), Vector(4,4)) == Vector(1,1)

    def test_if_non_straight_move_gives_fractional_result(self):
        a = makeUnitVector(Vector(5,4), Vector(2,3))
        assert makeUnitVector(Vector(5,4), Vector(2,3)) == Vector(-1,-0.3333333333333333)

    def test_if_moving_down_gives_negative_result(self):
        a = makeUnitVector(Vector(5,4), Vector(3,2))
        assert makeUnitVector(Vector(5,4), Vector(3,2)) == Vector(-1,-1)

#test vector class
class TestVectorClass:
    def test_if_vector_class_exists(self):
        try:
            vector = Vector(1,1)
        except NameError:
            pytest.fail("Vector class does not exist")

    def test_if_vector_addition_gives_expected_result1(self):
        vector1 = Vector(1,1)
        vector2 = Vector(1,1)
        assert vector1 + vector2 == Vector(2,2)

    def test_if_vector_addition_gives_expected_result2(self):
        vector1 = Vector(3,1)
        vector2 = Vector(1,4)
        assert vector1 + vector2 == Vector(4,5)

    def test_if_vector_addition_gives_expected_result3(self):
        vector1 = Vector(9,2)
        vector2 = Vector(5,7)
        assert vector1 + vector2 == Vector(14,9)

    def test_if_vector_addition_gives_expected_result4(self):
        vector1 = Vector(11,11)
        vector2 = Vector(10,6)
        assert vector1 + vector2 == Vector(21,17)

    def test_if_vector_addition_gives_expected_result5(self):
        vector1 = Vector(7,8)
        vector2 = Vector(7,8)
        assert vector1 + vector2 == Vector(14,16)

    def test_if_vector_substraction_gives_excpected_result1(self):
        vector1 = Vector(31,2)
        vector2 = Vector(2,1)
        assert vector1 - vector2 == Vector(29,1)

    def test_if_vector_substraction_gives_excpected_result2(self):
        vector1 = Vector(4,7)
        vector2 = Vector(2,3)
        assert vector1 - vector2 == Vector(2,4)

    def test_if_vector_substraction_gives_excpected_result3(self):
        vector1 = Vector(2,5)
        vector2 = Vector(4,8)
        assert vector1 - vector2 == Vector(-2,-3)

    def test_if_vector_substraction_gives_excpected_result4(self):
        vector1 = Vector(15,14)
        vector2 = Vector(1,1)
        assert vector1 - vector2 == Vector(14,13)

    def test_if_vector_substraction_gives_excpected_result5(self):
        vector1 = Vector(0,0)
        vector2 = Vector(0,0)
        assert vector1 - vector2 == Vector(0,0)

    def test_if_vector_equality_gives_expected_result1(self):
        vector1 = Vector(1,1)
        vector2 = Vector(1,1)
        assert vector1 == vector2

    def test_if_vector_equality_gives_expected_result2(self):
        vector1 = Vector(1,1)
        vector2 = Vector(2,1)
        assert vector1 != vector2

    def test_if_vector_equality_gives_expected_result3(self):
        vector1 = Vector(1,1)
        vector2 = Vector(-1,-1)
        assert vector1 != vector2

    def test_if_vector_equality_gives_expected_result4(self):
        vector1 = Vector(0,1)
        vector2 = Vector(1,0)
        assert vector1 != vector2

    def test_if_vector_equality_gives_expected_result5(self):
        vector1 = Vector(1.0,1)
        vector2 = Vector(1,1)
        assert vector1 == vector2

    def test_if_vector_substraction_results_can_be_negative1(self):
        vector1 = Vector(1,1)
        vector2 = Vector(2,2)
        assert vector1 - vector2 == Vector(-1,-1)

    def test_if_vector_substraction_results_can_be_negative2(self):
        vector1 = Vector(1,1)
        vector2 = Vector(2,2)
        assert vector1 - vector2 == Vector(-1,-1)

    def test_if_vector_substraction_results_can_be_negative3(self):
        vector1 = Vector(1,1)
        vector2 = Vector(2,2)
        assert vector1 - vector2 == Vector(-1,-1)

    def test_if_vector_substraction_results_can_be_negative4(self):
        vector1 = Vector(1,1)
        vector2 = Vector(2,2)
        assert vector1 - vector2 == Vector(-1,-1)

    def test_if_vector_substraction_results_can_be_negative5(self):
        vector1 = Vector(1,1)
        vector2 = Vector(2,2)
        assert vector1 - vector2 == Vector(-1,-1)

    def test_if_vector_initialization_with_no_arguments_gives_zero_vector(self):
        vector = Vector()
        assert vector == Vector(0,0)