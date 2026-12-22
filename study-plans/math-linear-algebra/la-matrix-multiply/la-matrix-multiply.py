import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """
    A = np.asarray(A,dtype = np.float64)
    B = np.asarray(B,dtype = np.float64)
    return A@B
    # A = np.asarray(A,dtype = np.float64)
    # B = np.asarray(B,dtype = np.float64)
    # rows = A.shape[0]
    # cols = B.shape[1]
    # ans = np.zeros((rows,cols),dtype = np.float64)
    # for r in range(rows):
    #     for c in range(cols):
    #         ans[r][c] = np.dot(A[r],B[:,c])
    # return ans
    # rows = len(A)
    # cols = len(B[0])
    # res = np.zeros((rows,cols),dtype = np.float64)
    # for i in range(rows):
    #     for j in range(cols):
    #         s = 0
    #         for k in range(len(A[0])):
    #             s += (A[i][k]*B[k][j])
    #         res[i][j] = s
    # return res