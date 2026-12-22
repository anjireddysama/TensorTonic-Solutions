import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """
    A = np.asarray(A,dtype = np.float64)
    B = np.asarray(B,dtype = np.float64)
    rows = A.shape[0]
    cols = B.shape[1]
    ans = np.zeros((rows,cols),dtype = np.float64)
    for r in range(rows):
        for c in range(cols):
            ans[r][c] = np.dot(A[r],B[:,c])
    return ans