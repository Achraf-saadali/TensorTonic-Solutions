import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transpose as a float64 array.
    """
    n , m = len(A) , len(A[0])
    return np.asarray([[A[i][j] for i in range(n)] for j in range(m)] , dtype = np.float64)