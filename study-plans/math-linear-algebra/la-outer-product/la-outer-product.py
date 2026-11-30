import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """
    u , v = np.asarray(u ,dtype = np.float64) , np.asarray(v , dtype = np.float64)

    return u[:,np.newaxis]*v[np.newaxis , :]