import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """
    # Write code here
    v = np.asarray(v , dtype = np.float64)
    dim = np.ndim(v)
    if dim == 1:
        norm = np.sqrt(np.sum(v**2))
        return np.zeros(v.shape,dtype = np.float64) if norm == 0 else v/norm
    else:
        norm = np.sqrt(np.sum(v**2,axis = 1,keepdims=True))
        res = np.divide(v,norm,out = np.zeros(v.shape),where=norm!=0)
        return res