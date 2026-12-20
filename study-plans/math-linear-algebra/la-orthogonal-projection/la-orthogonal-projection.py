import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    """
    Returns the float64 projector onto the column space of A.
    """
    A = np.asarray(A , dtype = np.float64)

    C = A.T@A

    
    
    inv = np.linalg.solve(C , np.eye(C.shape[0]))
    

    return A@inv@A.T