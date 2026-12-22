import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    # s = 0
    # for i in range(len(A)):
    #     s += A[i][i]
    # return float(s)
    A = np.asarray(A,dtype = np.float64)
    rows,cols = np.shape(A)
    trace = 0
    for elem in range(rows):
        trace += A[elem,elem]
    return trace