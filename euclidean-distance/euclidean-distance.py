import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    x = np.asarray(x,dtype = np.float64)
    y = np.asarray(y,dtype = np.float64)
    arr = x-y
    ans = np.sqrt(np.sum(arr**2))
    return ans