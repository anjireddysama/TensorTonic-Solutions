import numpy as np

def reshape_array(data: list, operation: str) -> np.ndarray:
    """
    Returns a float64 array with the shape selected by operation.
    """
    if operation == "flatten":
        data = np.asarray(data,dtype=np.float64)
        return data.flatten()
    elif operation == "transpose":
        return np.asarray(data,dtype=np.float64).transpose()
    data = np.asarray(data,dtype=np.float64)
    return np.expand_dims(data,axis=0)