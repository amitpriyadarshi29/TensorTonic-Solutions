import numpy as np

def generate_random_array(shape: list, kind: str, seed: int) -> np.ndarray:
    """
    Returns a seeded 2D float64 random array with the requested shape.
    """
    size = (shape[0], shape[1])

    rng = np.random.default_rng(seed=seed)

    if kind == 'uniform':
        np_array = np.array(rng.random(size))
    else:
        np_array = np.array(rng.standard_normal(shape))

    return np_array
        