import numpy as np

def skewness_kurtosis(data: list) -> dict:
    """
    Returns adjusted statistics and their interpretations in a dictionary.
    """
    n = len(data)
    X = np.asarray(data)
    mean = np.mean(X)

    std_dev = np.var(X , ddof = 1)**(0.5)

    skewness = n/((n-1)*(n-2)*(std_dev**(3))) * np.sum((X-mean)**3)
    skewness = round(skewness , 4)

    kurtosis = n*(n+1) / ((n-1)*(n-2)*(n-3)*(std_dev**(4)))* np.sum((X-mean)**4) - 3*(n-1)**2/((n-2)*(n-3))
    kurtosis = round(kurtosis , 4)

    skew_interpretation = ("right-skewed" if skewness > 0.5 else None ) or ("left-skewed" if skewness < -0.5 else None ) or "approximately symmetric"

    kurtosis_interpretation = ("platykurtic" if kurtosis < -1 else None ) or("leptokurtic" if kurtosis > 1 else None) or "mesokurtic"



    return {
        "skewness" : skewness , 
        "kurtosis" :kurtosis , 
        "skew_interpretation" :skew_interpretation , 
        "kurtosis_interpretation": kurtosis_interpretation
    }

    
    

    
    
    