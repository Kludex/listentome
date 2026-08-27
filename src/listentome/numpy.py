from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from ._backend import DType

if TYPE_CHECKING:
    import numpy.typing as npt

__all__ = ["from_array", "to_array"]


def to_array(block: bytes, *, channels: int, dtype: DType) -> npt.NDArray[Any]:
    """Convert a raw block into a `(frames, channels)` NumPy array."""
    np = _numpy()
    return cast("npt.NDArray[Any]", np.frombuffer(block, dtype=dtype).reshape(-1, channels))


def from_array(array: npt.NDArray[Any], *, dtype: DType) -> bytes:
    """Convert a NumPy array into raw bytes suitable for `write()`."""
    np = _numpy()
    return cast(bytes, np.ascontiguousarray(array, dtype=dtype).tobytes())


def _numpy() -> Any:
    try:
        import numpy
    except ImportError as exc:  # pragma: no cover - numpy is installed in the dev environment
        raise ImportError("NumPy is required for listentome.numpy; install `listentome[numpy]`") from exc
    return numpy
