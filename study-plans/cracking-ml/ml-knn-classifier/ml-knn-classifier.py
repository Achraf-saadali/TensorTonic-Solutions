import numpy as np

def knn_classifier(X_train: list, y_train: list, X_test: list, k: int) -> list:
    """
    Returns one predicted label for each test row.
    """
    X_tr ,X_te  , y_tr= (np.asarray(X_train , dtype = np.float64) ,
                  np.asarray(X_test , dtype = np.float64),
                 np.asarray(y_train , dtype = np.float64)
                 )

    num_test = X_te.shape[0]
    y = []

    for x_test in X_te :
        distances = np.linalg.norm(X_tr - x_test , ord = 2 , axis = 1 )
        k_best = np.argsort(distances)[:k]

        classes = y_tr[k_best].tolist()
        
        result = max(classes , key =  lambda v :( classes.count(v) , -v))
        
        y.append(result)
        


    return y
        

    




    return y
    
    
