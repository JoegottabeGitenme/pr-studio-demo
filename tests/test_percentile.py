import pytest

from percentile import median, percentile, percentile_band


def test_percentile_endpoints():
    values = [10, 20, 30, 40]
    assert percentile(values, 0) == 10
    assert percentile(values, 100) == 40


def test_percentile_interpolates():
    assert percentile([10, 20, 30], 50) == 20
    assert percentile([1, 2, 3, 4], 25) == 1.75


def test_median():
    assert median([5, 1, 3, 2, 4]) == 3
    assert median([1, 2, 3, 4]) == 2.5


def test_single_value():
    assert percentile([7], 37) == 7


def test_rejects_bad_input():
    with pytest.raises(ValueError):
        percentile([], 50)
    with pytest.raises(ValueError):
        percentile([1, 2], 101)
    with pytest.raises(ValueError):
        percentile_band([1, 2], 60)


def test_band_is_symmetric():
    assert percentile_band([1, 2, 3, 4, 5], 25) == (2, 4)
