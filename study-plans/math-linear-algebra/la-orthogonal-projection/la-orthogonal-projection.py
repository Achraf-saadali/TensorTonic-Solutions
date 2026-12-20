import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    """
    Returns the float64 projector onto the column space of A.
    """
    A = np.asarray(A , dtype = np.float64)

    C = A.T@A
    def comatrice(C):
        n = C.shape[0]
        cof = np.zeros((n, n))
    
        for i in range(n):
            for j in range(n):
                minor = np.delete(np.delete(C, i, axis=0), j, axis=1)
                cof[i, j] = (-1)**(i+j) * np.linalg.det(minor)
    
        return cof

    inv = comatrice(C).T / np.linalg.det(C)
    

    return A@inv@A.T