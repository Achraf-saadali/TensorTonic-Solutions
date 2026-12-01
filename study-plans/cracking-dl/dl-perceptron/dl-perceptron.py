import numpy as np

def perceptron(X: list, y: list, lr: float = 0.1, epochs: int = 100) -> tuple:
    """
    Returns the trained weight list and bias.
    """
    X,y = (np.asarray(X , dtype = np.float64) , 
          np.asarray(y , dtype = np.float64))

    n , d = X.shape
    w , b = np.zeros((d , )) ,  0
    for _ in range(epochs) :
        for i in range(n):
            Z = w@X[i] + b 
            y_h = (Z >= 0).astype(int)
            error = y[i] - y_h

            w += lr*(error)*X[i]

            b += lr*(error)

        

        

        

        

    return w,b