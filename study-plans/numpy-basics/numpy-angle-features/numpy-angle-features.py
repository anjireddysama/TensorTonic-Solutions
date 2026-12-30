import numpy as np

def angle_features(angles: list) -> np.ndarray:
    """
    Returns a (3, n) float64 array with sine, cosine, and tangent rows.
    """
    # 2pi rads = 360 degrees
    # pi rads = 180 degrees
    # rad = 57.2957795 degrees
    angles = np.asarray(angles,dtype=np.float64)
    return np.stack([np.sin(angles),np.cos(angles),np.tan(angles)])