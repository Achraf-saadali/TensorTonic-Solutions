import numpy as np

def discrete_moments(values: list, probabilities: list) -> list:
    """
    Returns the first moment, second moment, variance, and standard deviation.
    """
    one = sum(x* p for x , p in zip(values , probabilities))
    two = sum(p * x**2 for x , p in zip(values , probabilities))
    variance = sum(p * (x - one)**2 for x , p in zip(values , probabilities))

    std_dev = variance **(0.5)

    return one , two , variance , std_dev
