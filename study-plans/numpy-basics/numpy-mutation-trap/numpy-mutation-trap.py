import numpy as np

def original_and_clipped(data: list, row_idx: int, lo: float, hi: float) -> np.ndarray:
    """
    Returns a (2, n) float64 array: original row, then clipped row.
    """
    # data = np.asarray(data,dtype=np.float64)
    # original = data[row_idx]
    # duplicate = original.copy()
    # duplicate[duplicate < lo ]  = lo
    # duplicate[duplicate > hi ] = hi
    # return np.stack([original,duplicate])
    data = np.array(data,dtype=np.float64)
    original = data[row_idx]
    return np.stack([original,np.clip(original,lo,hi)])