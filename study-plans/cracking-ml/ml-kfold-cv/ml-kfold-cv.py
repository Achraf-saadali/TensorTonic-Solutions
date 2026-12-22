import numpy as np

def kfold_cv(X: list, y: list, model_fn, k: int = 5, seed: int = 42) -> tuple:
    
    X_np  = np.asarray(X) 
    
    y_np = np.asarray(y)
    n , m = X_np.shape

    rng = np.random.RandomState(seed )
    suffled_idc = rng.permutation(n)

    X_new , y_new = X_np[suffled_idc] , y_np[suffled_idc]
    X_spplited  , y_spplited = np.array_split(X_new , k) , np.array_split(y_new , k)
    predictions = []
    accuracies = [0]*k
    for i in range(k):
        X_val = X_spplited[i]
        y_val = y_spplited[i]
        X_train = np.concatenate(
            X_spplited[:i] + X_spplited[i+1:], axis=0
        )

        y_train = np.concatenate(
            y_spplited[:i] + y_spplited[i+1:], axis=0
        )
        
        model = model_fn(X_train, y_train)
        predicted = model(X_val)
        error = abs(predicted - y_val)
        t_p  = np.sum(np.where((error <= 1e-4) & (y_val == 1), 1, 0 ))
        t_n  = np.sum(np.where((error <= 1e-4) & (y_val == 0), 1, 0 ))
        accuracies[i] = (t_p + t_n ) / X_val.shape[0]
        

        


    return accuracies , np.mean(accuracies) 
