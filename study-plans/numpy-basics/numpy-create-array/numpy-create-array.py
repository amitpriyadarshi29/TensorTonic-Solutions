import numpy as np

def create_array(data: list) -> np.ndarray:
    """
    Returns a 2D float64 array with the same values and shape as data.
    """
    np_array = np.array(data, dtype=np.float64)

    return np_array

