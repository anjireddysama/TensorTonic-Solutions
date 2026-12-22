import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a = np.asarray(a,dtype=np.float64)
    b = np.asarray(b,dtype=np.float64)
    dot_product = np.dot(a,b)
    norm_a = np.sqrt(np.sum(a**2))
    norm_b = np.sqrt(np.sum(b**2))
    if dot_product == 0.0:
        return 0.0
    else:
        return (dot_product)/((norm_a)*(norm_b))