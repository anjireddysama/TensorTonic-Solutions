import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transpose as a float64 array.
    """
    A = np.asarray(A,dtype = np.float64)
    row,col = np.shape(A)
    B = np.zeros((col,row),dtype = np.float64)
    for i in range(col):
        for j in range(row):
            B[i][j] = A[j][i]
    return B