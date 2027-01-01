import pytest

from solver import add, clamp, is_even, mean, multiply


def test_add():
    assert add(2, 3) == 5


def test_multiply():
    assert multiply(4, 5) == 20


def test_is_even():
    assert is_even(4)
    assert not is_even(7)


def test_clamp():
    assert clamp(15, 0, 10) == 10
    assert clamp(-1, 0, 10) == 0
    assert clamp(5, 0, 10) == 5


def test_clamp_rejects_inverted_bounds():
    with pytest.raises(ValueError):
        clamp(5, 10, 0)


def test_mean():
    assert mean([2, 4, 6]) == 4


def test_mean_rejects_empty():
    with pytest.raises(ValueError):
        mean([])
