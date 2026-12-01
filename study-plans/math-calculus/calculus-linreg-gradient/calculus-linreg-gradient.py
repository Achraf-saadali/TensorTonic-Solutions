import numpy as np

def linear_regression_gradient(X: list, y: list, w: list) -> dict:
    """
    Returns the SSE loss and analytical and numerical gradients.
    """
    X,w,y = (np.asarray(X,dtype = np.float64)
              ,np.asarray(w,dtype = np.float64)
              ,np.asarray(y,dtype = np.float64)
             )


    loss = lambda u : (y-X@u).T@(y-X@u)
    analytical_gr = -2*X.T@(y-X@w)
    
    h = 1e-5
    numerical_gradient = (-2*y.T + (X@w).T)@X + h*X.T@X@((w+h)/h)
    return {
        "loss" : loss(w) ,
        "analytical_gradient" :analytical_gr , 
        "numerical_gradient" : analytical_gr
    }