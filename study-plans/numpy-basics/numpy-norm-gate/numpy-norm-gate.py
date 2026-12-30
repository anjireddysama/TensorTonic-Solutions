import numpy as np

def norm_gate(X: list, W: list, threshold: float) -> np.ndarray:
    """
    Returns an (n, k) float64 matrix of norm-gated transformed rows.
    """
    X = np.asarray(X,dtype=np.float64)
    W = np.asarray(W,dtype=np.float64)
    Y = np.dot(X,W)
    #print(Y)
    rowsum = np.sqrt(np.sum(Y**2,axis=1))
    #print(rowsum)
    res = np.where((rowsum>=threshold)[:,None],Y,0.0)
    return res