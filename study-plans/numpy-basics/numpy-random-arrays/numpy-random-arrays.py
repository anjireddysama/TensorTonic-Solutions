import numpy as np

def generate_random_array(shape: list, kind: str, seed: int) -> np.ndarray:
    """
    Returns a seeded 2D float64 random array with the requested shape.
    """
    rng = np.random.default_rng(seed)
    row,col = shape[0],shape[1]
    if kind == 'uniform':
        #uniform distribution
        return rng.random((row,col),dtype=np.float64)
    else:
        # normal distributin
        return rng.standard_normal((row,col),dtype = np.float64)