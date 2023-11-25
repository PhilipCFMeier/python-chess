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

        def test_if_can__handle_additional_commas(self):
            assert parse_into_plain_position("a1,,,") == (1,1)

        def test_if_can__handle_additional_whitespace(self):
            assert parse_into_plain_position("a1   ") == (1,1)

        def test_if_can__handle_additional_whitespace_and_commas(self):
            assert parse_into_plain_position("a1   ,,,") == (1,1)

        def test_if_can__handle_additional_whitespace_and_commas_and_newlines(self):
            assert parse_into_plain_position("a1   ,,,\n") == (1,1)

        class TestParseAndConvertPosition:
            def test_parse_and_convert_position1(self):
                assert parse_and_convert_position("a1") == (1,1)

            def test2(self):
                assert False
            
            def test3(self):
                assert False

            def test4(self):
                assert False

            def test5(self):
                assert False
        
        class TestIfPositionIsUnique:
            def test_is_configuration_position_unique1(self):
                assert False

            def test2(self):
                assert False
            
            def test3(self):
                assert False

            def test4(self):
                assert False

            def test5(self):
                assert False

        
