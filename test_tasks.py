import pytest
from tasks import (
    abs_range_generator,
    get_first_abs_values,
    password_generator,
    get_passwords,
    get_first_three_products,
    parallel_password_generator
)


def test_abs_range_normal():
    assert get_first_abs_values(-5, 2) == [5, 4, 3, 2]


def test_abs_range_less_than_four():
    assert get_first_abs_values(-1, 0) == [1, 0]


def test_abs_range_invalid():
    with pytest.raises(ValueError):
        list(abs_range_generator(5, 2))
    with pytest.raises(ValueError):
        list(abs_range_generator(3, 3))


def test_password_generator():
    pwds = get_passwords(count=5, length=12)
    assert len(pwds) == 5
    for p in pwds:
        assert len(p) == 12
        assert isinstance(p, str)


def test_password_generator_invalid():
    with pytest.raises(ValueError):
        next(password_generator(0))


def test_pairwise_multiply_normal():
    assert get_first_three_products([2, 3, 4, 5], [10, 20, 30, 40]) == [20, 60, 120]


def test_pairwise_multiply_short_list():
    with pytest.raises(ValueError):
        get_first_three_products([1, 2], [3, 4])


def test_parallel_passwords():
    res = list(parallel_password_generator(total_count=100, length=12, workers=2))
    assert len(res) == 100
    assert all(len(p) == 12 for p in res)
