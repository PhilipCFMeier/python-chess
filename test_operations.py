class TestOperations:
    class TestParseIntoPlainPosition:
        def test_if_valid_position_returns_expected_result1(self):
            assert parse_into_plain_position("a1") == (1,1)

        def test_if_valid_poisiton_at_upper_bound_returns_expected_result(self):
            assert parse_into_plain_position("b2") == (2,2)

        def test_if_valid_poisiton_at_lower_bound_returns_expected_result(self):
            assert parse_into_plain_position("c3") == (3,3)

        def test_parse_if_oob_raises_exception(self):
            with pytest.raises(IOError):
                parse_into_plain_position("a0")

        

        
