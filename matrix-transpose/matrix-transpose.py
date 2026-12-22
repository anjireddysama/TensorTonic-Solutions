import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    row = len(A)
    col = len(A[0])
    ans = []
    for i in range(0,col):
        temp = []
        for j in range(0,row):
            temp.append(A[j][i])
        ans.append(temp)
    return np.asarray(ans)