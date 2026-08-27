from __future__ import annotations

import numpy as np

from listentome.numpy import from_array, to_array


def test_roundtrip() -> None:
    array = np.arange(8, dtype="float32").reshape(4, 2)
    block = from_array(array, dtype="float32")
    assert to_array(block, channels=2, dtype="float32").tolist() == array.tolist()


def test_to_array_shape() -> None:
    block = bytes(2 * 3 * 2)
    assert to_array(block, channels=3, dtype="int16").shape == (2, 3)
