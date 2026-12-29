import numpy as np

def scale_cols(data: list, weights: list) -> np.ndarray:
    """
    Returns a float64 matrix with each column multiplied by its weight.
    """
    x = np.asarray(data,dtype=np.float64)
    w = np.asarray(weights,dtype=np.float64)
    w = w[np.newaxis,:]
    return x*w