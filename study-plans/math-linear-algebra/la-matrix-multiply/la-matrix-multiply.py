import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """

    n , m , p = len(A) , len(B) , len(B[0])

    C = [[sum(A[i][k]*B[k][j] for k in range(m))for j in range(p)] for i in range(n)]


    return np.asarray(C , dtype = np.float64)

