import numpy as np
import math
def normalize_3d(v: list) -> np.ndarray:
    # """
    # Returns a NumPy array with the same shape as v.
    # """
    # # Write code here
    # def normalizing(vector):
    #     val = 0.0
    #     for component in vector:
    #         val += (component*component)
    #         norm = math.sqrt(val)
    #     if norm == 0:
    #         return [0.0,0.0,0.0]
    #     temp = []
    #     for component in vector:
    #         temp.append(component/norm)
    #     return temp
    # v = np.asarray(v,dtype = np.float64)
    # if np.ndim(v) != 1:
    #     res = []
    #     for vector in v:
    #         res.append(normalizing(vector))
    #     return np.array(res,dtype = float)
    # else:
    #     return np.array(normalizing(v),dtype = float)
    v = np.asarray(v , dtype = np.float64)
    dim = np.ndim(v)
    if dim == 1:
        norm = np.sqrt(np.sum(v**2))
        return np.zeros(v.shape,dtype = np.float64) if norm == 0 else v/norm
    else:
        norm = np.sqrt(np.sum(v**2,axis = 1,keepdims=True))
        res = np.divide(v,norm,out = np.zeros(v.shape,dtype=float),where=norm!=0)
        return res