import numpy as np

def row_summary(data: list, threshold: float) -> np.ndarray:
    """
    Returns a float64 array of shape (3, m, n): mask, any-row, all-row.
    """
    # data = np.asarray(data,dtype=np.float64)
    # mask = data > threshold
    # elem_mask = mask.astype(np.float64)
    # any = np.any(mask,axis=1)
    # all = np.all(mask,axis=1)
    # any_row = np.where(any[:,np.newaxis],data,0)
    # all_row = np.where(all[:,np.newaxis],data,0)
    # return np.stack([elem_mask,any_row,all_row])
    data = np.asarray(data,np.float64)
    elem_mask = np.where(data>threshold,1.0,0.0)
    any_row = np.where((data>threshold).any(axis=1,keepdims=True),data,0.0)
    all_row = np.where((data>threshold).all(axis=1,keepdims=True),data,0.0)
    return np.stack([elem_mask,any_row,all_row])