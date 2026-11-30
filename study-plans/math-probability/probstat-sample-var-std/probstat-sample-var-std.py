import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns sample variance and standard deviation as Python floats.
    """
    x = np.asarray(x , dtype = np.float64)

    return {
        
        "variance" : np.var(x , ddof = 1),
        "std_dev" : np.var(x ,ddof = 1)**(1/2)
    }