import numpy as np

def summarize(data: list, axis: int) -> np.ndarray:
    """
    Returns float64 rows of mean, standard deviation, minimum, and maximum.
    """
    data = np.asarray(data,dtype=np.float64)
    avg = np.mean(data,axis=axis)
    std = np.std(data,axis=axis)
    maxi = np.max(data,axis=axis)
    mini = np.min(data,axis=axis)
    #print(avg,std,mini,maxi)
    return np.stack([avg,std,mini,maxi])