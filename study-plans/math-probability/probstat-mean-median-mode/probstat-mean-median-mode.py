import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns mean, median, and mode as Python floats in a dictionary.
    """
    mode = max(x , key = lambda  v : (x.count(v) ,-v) )
    x.sort()
    n = len(x)
    mean = (1/n) * sum(x)

    median = x[n//2] if (n & 1 ) else  (x[n//2] + x[n//2 - 1]) / 2

    return {
        "mean" :  mean ,
        "median" : median , 
        "mode" : mode 
    }