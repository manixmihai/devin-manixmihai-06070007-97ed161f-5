"""Comprehensive tests for math_helpers module."""

import pytest

from src.utils.math_helpers import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
    standard_deviation,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_positive(self):
        assert factorial(5) == 120

    def test_one(self):
        assert factorial(1) == 1

    def test_large(self):
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="not defined for negative"):
            factorial(-1)

    def test_non_int_raises(self):
        with pytest.raises(TypeError, match="Expected int"):
            factorial(3.5)  # type: ignore[arg-type]


class TestFibonacci:
    def test_first_five(self):
        assert fibonacci(5) == [0, 1, 1, 2, 3]

    def test_zero(self):
        assert fibonacci(0) == []

    def test_negative(self):
        assert fibonacci(-1) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_non_int_raises(self):
        with pytest.raises(TypeError, match="Expected int"):
            fibonacci(2.5)  # type: ignore[arg-type]


class TestIsPrime:
    def test_small_primes(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True
        assert is_prime(7) is True

    def test_non_prime(self):
        assert is_prime(4) is False
        assert is_prime(6) is False
        assert is_prime(9) is False

    def test_edge_cases(self):
        assert is_prime(0) is False
        assert is_prime(1) is False
        assert is_prime(-5) is False

    def test_larger_prime(self):
        assert is_prime(97) is True
        assert is_prime(101) is True

    def test_larger_composite(self):
        assert is_prime(100) is False
        assert is_prime(49) is False


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(0, 5) == 5
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_with_zero(self):
        assert lcm(0, 5) == 0
        assert lcm(5, 0) == 0

    def test_same(self):
        assert lcm(5, 5) == 5


class TestMean:
    def test_simple(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([42]) == 42.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty sequence"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([5]) == 5

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty sequence"):
            median([])


class TestStandardDeviation:
    def test_uniform(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 0.01

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty sequence"):
            standard_deviation([])


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_low(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_high(self):
        assert clamp(15, 0, 10) == 10

    def test_at_boundary(self):
        assert clamp(0, 0, 10) == 0
        assert clamp(10, 0, 10) == 10

    def test_inverted_bounds_raises(self):
        with pytest.raises(ValueError, match="low must be <= high"):
            clamp(5, 10, 0)
