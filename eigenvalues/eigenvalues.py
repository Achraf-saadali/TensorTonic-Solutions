import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    eig_val , _ = np.linalg.eig(matrix)

    return np.sort(eig_val)

