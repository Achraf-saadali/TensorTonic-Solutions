import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a float.
    """
    x , y = np.asarray(x , dtype = np.float64) , np.asarray(y , dtype = np.float64)

    return np.linalg.norm(x-y , ord = 2)