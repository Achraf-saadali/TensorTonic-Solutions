import numpy as np

def matrix_determinant(A: list) -> float:
    """
    Returns the determinant as a Python float.
    """
    n = len(A)
    if n == 1 :
        return A[0][0]

    elif n == 2 :
        return A[0][0]*A[1][1] - A[1][0]*A[0][1]


    return sum((-1)**(i)*A[i][0]*matrix_determinant([[A[p][q] for p in range(n) if p != i ] for q in range(n) if q != 0]) for i in range(n) )