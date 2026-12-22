import numpy as np

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the impurity as a float.
    """
    # Write code here
    n_l , n_r  = len(y_left) , len(y_right)
    n = n_l + n_r
    if n == 0 :
        return 0

    def g_s(arr : list):
        arr = np.asarray(arr , dtype = np.float64)
        n = len(arr)
        _ , counts = np.unique(arr , return_counts = True)

        sumed = np.sum((counts/n)**2)

        return 1- sumed
        


    return ((n_l * g_s(y_left)) + (n_r * g_s(y_right)) )/n


    
    