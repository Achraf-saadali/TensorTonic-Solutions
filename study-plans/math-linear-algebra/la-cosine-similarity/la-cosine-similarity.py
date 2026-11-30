import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a float.
    """
    a , b = np.asarray(a , dtype = np.float64) , np.asarray(b , dtype = np.float64)


    norm_a_b = np.linalg.norm(a , ord = 2)*np.linalg.norm(b , ord = 2)

    return 0.0 if norm_a_b == 0 else np.dot(a,b)/norm_a_b