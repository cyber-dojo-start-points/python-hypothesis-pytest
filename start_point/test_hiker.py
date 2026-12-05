from hypothesis import given, strategies as st

from hiker import answer

@given(st.integers(min_value=2, max_value=36))
def test_answer_reads_back_as_42_in_every_base(base: int) -> None:
    assert int(answer(base), base) == 42
