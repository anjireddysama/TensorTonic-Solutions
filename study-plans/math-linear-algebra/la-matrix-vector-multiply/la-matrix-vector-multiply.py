import numpy as np

def matrix_vector_multiply(A: list, x: list) -> np.ndarray:
    """
    Returns the matrix-vector product as a float64 array.
    """
    x = np.asarray(x,dtype = np.float64)
    y = []
    for i in range(len(A)):
        temp = np.dot(x,np.asarray(A[i],dtype = np.float64))
        y.append(temp)
    return np.asarray(y,dtype = np.float64)