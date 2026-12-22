import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    x = np.asarray(x,dtype = np.float64)
    y = np.asarray(y,dtype = np.float64)
    return np.sum(np.abs(x-y))