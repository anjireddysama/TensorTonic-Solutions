import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """
    # u = np.asarray(u,dtype = np.float64)
    # v = np.asarray(v,dtype = np.float64)
    # res = np.ones((len(u),len(v)),dtype = np.float64)
    # for row in range(len(u)):
    #     res[row] = np.dot(u[row],v)
    # return res
    return np.outer(u,v)