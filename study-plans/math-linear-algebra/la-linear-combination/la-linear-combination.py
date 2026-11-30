import numpy as np

def linear_combination(vectors: list, coefficients: list) -> np.ndarray:
    """
    Returns the weighted sum as a float64 vector.
    """
    vec , coef = np.asarray(vectors , dtype = np.float64)  , np.asarray(coefficients , dtype = np.float64)

    return vec.T@coef

    