import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """
    n  , m  , p = len(A) , len(B[0]) , len(B)
    res = [[sum(A[i][k]*B[k][j] for k in range(p)) for j in range(m)] for i in range(n)]

    return np.asarray(res , dtype = np.float64)