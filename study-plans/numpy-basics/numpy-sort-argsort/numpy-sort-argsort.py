import numpy as np

def sort_with_indices(data: list, axis: int) -> np.ndarray:
    """
    Returns a (2, m, n) float64 array of sorted values and source indices.
    """
    data = np.asarray(data,dtype=np.float64)
    arr = np.sort(data,axis=axis)
    idx = np.argsort(data,axis=axis)
    return np.stack([arr,idx])