import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> float:
    """
    Compute the Euclidean (L2) norm of a non-empty real vector. Entries may be extremely
    large or extremely small, so the computation must not overflow or underflow.

    Returns:
        The norm as a Python float. The all-zero vector has norm `0.0`.
    """
    arr = np.asarray(x)
    m = float(np.max(arr))
    if m == 0:
        return 0.0
    return m * float(np.sqrt(np.sum((arr / m) ** 2)))
