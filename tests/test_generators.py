import pytest
from src.generators import count_up, take, batch, flatten_generator, pipeline


def test_count_up_basic():
    gen = count_up(0)
    assert take(gen, 4) == [0, 1, 2, 3]


def test_count_up_with_step():
    gen = count_up(0, step=5)
    assert take(gen, 3) == [0, 5, 10]


def test_take_less_than_available():
    gen = count_up(1)
    assert take(gen, 3) == [1, 2, 3]


def test_take_empty():
    assert take(iter([]), 5) == []


def test_batch_even():
    result = list(batch(range(6), 2))
    assert result == [[0, 1], [2, 3], [4, 5]]


def test_batch_with_remainder():
    result = list(batch(range(5), 2))
    assert result == [[0, 1], [2, 3], [4]]


def test_batch_empty():
    assert list(batch([], 3)) == []


def test_flatten_generator_nested():
    nested = [1, [2, 3], [4, [5, 6]]]
    assert list(flatten_generator(nested)) == [1, 2, 3, 4, 5, 6]


def test_flatten_already_flat():
    assert list(flatten_generator([1, 2, 3])) == [1, 2, 3]


def test_pipeline_filters_and_transforms():
    result = list(pipeline([1, 2, 3, 4, 5], multiplier=3, min_value=3))
    assert result == [9, 12, 15]


def test_pipeline_no_items_pass_filter():
    result = list(pipeline([1, 2], multiplier=2, min_value=10))
    assert result == []
