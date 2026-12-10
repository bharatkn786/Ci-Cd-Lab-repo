"""Unit tests for src/transforms.py.

Run them with:  pytest -v   (from the repository root)
Each test_ function is one test. pytest finds them by their names.
"""
import pytest

from transforms import fare_bucket, is_valid_trip


@pytest.mark.parametrize(
    "fare, expected",
    [
        (5, "low"),
        (9.99, "low"),
        (10, "medium"),     # the boundary: exactly 10 is medium, not low
        (29.99, "medium"),
        (30, "high"),
        (None, "unknown"),  # missing fare
        (-3, "unknown"),    # refunds show up as negative fares
    ],
)
def test_fare_bucket(fare, expected):
    assert fare_bucket(fare) == expected


def test_normal_trip_is_valid():
    assert is_valid_trip(2.5, 12.0) is True


def test_zero_distance_is_invalid():
    assert is_valid_trip(0, 12.0) is False


def test_absurd_distance_is_invalid():
    assert is_valid_trip(250, 80.0) is False


def test_missing_values_are_invalid():
    assert is_valid_trip(None, 12.0) is False
    assert is_valid_trip(2.5, None) is False


def test_very_large_fare_is_high():
    assert fare_bucket(1000) == "high"


def test_negative_fare_is_invalid():
    # Regression test: refunds (negative fares) must never count as trips.
    assert is_valid_trip(2.5, -3.0) is False
