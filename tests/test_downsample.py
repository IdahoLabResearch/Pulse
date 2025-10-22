# Copyright 2025, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest

from ..src import Pulse

import random

# Set a seed for reproducibility
random.seed(42)

# Set a few defaults for testing
n = 10
default_threshold = 90
default_proportion = 5

# Generate 25 random float values for each list
x = sorted([round(random.uniform(0, 10), 2) for _ in range(25)])
y = [round(random.uniform(-10, 10), 2) for _ in range(25)]


pulse = Pulse()


def test_input_lengths():
    index_x = x.copy()
    del index_x[-1]

    with pytest.raises(IndexError):
        pulse.downsample(index_x, y, n)


def test_n():

    downsampled_x, downsampled_y = pulse.downsample(x, y, n)

    assert len(downsampled_x) == n
    assert len(downsampled_y) == n

    with pytest.raises(ValueError):
        pulse.downsample(x, y, 26)

    with pytest.raises(ValueError):
        pulse.downsample(x, y, 0)

    with pytest.raises(ValueError):
        pulse.downsample(x, y, -1)


def test_threshold():

    with pytest.raises(ValueError):
        pulse.downsample(x, y, n, 0, default_proportion)

    with pytest.raises(ValueError):
        pulse.downsample(x, y, n, -1, default_proportion)

    with pytest.raises(ValueError):
        pulse.downsample(x, y, n, 101, default_proportion)


def test_proportion():

    with pytest.raises(ValueError):
        pulse.downsample(x, y, n, default_threshold, -1)

    with pytest.raises(ValueError):
        pulse.downsample(x, y, n, default_threshold, 0)
