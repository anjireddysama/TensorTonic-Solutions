import numpy as np

def linear_combination(vectors: list, coefficients: list) -> np.ndarray:
    """
    Returns the weighted sum as a float64 vector.
    """
    vectors = np.asarray(vectors, dtype = np.float64)
    coefficients = np.asarray(coefficients, dtype = np.float64)
    res = np.zeros(vectors.shape[1],dtype = np.float64)
    for row in range(vectors.shape[0]):
        res += vectors[row]*coefficients[row]
    return res