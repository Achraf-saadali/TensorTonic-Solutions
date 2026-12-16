import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the float64 feature-correlation matrix.
    """
    X = np.asarray(X, dtype = np.float64)
    cov = np.cov(X , rowvar = False  , ddof = 0 )
    varaince = np.std(X , axis = 0 )

    return cov / (varaince[:,None] * varaince[None , : ])

    

    

    


    


    

     

   
    

    

    

    

    