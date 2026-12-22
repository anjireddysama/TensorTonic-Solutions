import numpy as np

def hadamard_product(A: list, B: list) -> np.ndarray:
    """
    Returns the element-wise product as a float64 array.
    """
    A = np.asarray(A,dtype = np.float64)
    B = np.asarray(B,dtype = np.float64)
    return A*B
    # C = np.zeros((len(A),len(A[0])),dtype = np.float64)
    # for i in range(len(A)):
    #     for j in range(len(A[0])):
    #         C[i][j] = A[i][j]*B[i][j]
    # return C
    