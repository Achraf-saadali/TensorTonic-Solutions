import numpy as np

def hessian_convexity_analysis(X: list, y: list) -> dict:
    """
    Returns the half-MSE Hessian, eigenvalues, and convexity.
    """
    X = np.asarray(X , dtype = np.float64)
    hessian =  (X.T@X )*(len(X)**(-1))
    eigen_values , _  = np.linalg.eigh(hessian)
    tolerance = 1e-8
    return {
        "hessian" : hessian , 
        "eigenvalues" : eigen_values ,
        "is_convex" : all(eigen_values+tolerance >= 0 )
    }