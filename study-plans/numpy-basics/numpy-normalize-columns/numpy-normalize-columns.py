import numpy as np

def normalize(data: list) -> np.ndarray:
    """
    Returns a float64 matrix standardized independently by column.
    """
    data = np.asarray(data,dtype=np.float64)
    avg = np.mean(data,axis=0)
    std_dev = np.std(data,axis=0)
    #print(avg,std_dev)
    return (data-avg)/std_dev