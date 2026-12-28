import numpy as np

def create_filled_array(shape: list, kind: str) -> np.ndarray:
    """
    Returns a 2D float64 array of zeros or ones with the requested shape.
    """
    if kind == "zeros":
        row,col = shape[0],shape[1]
        return np.zeros((row,col))
    else:
        row,col = shape[0],shape[1]
        return np.ones((row,col))