from math import exp, factorial

def poisson_distribution(lam: float, max_k: int) -> list:
    """
    Returns the PMF list, cumulative probability, and zero-event probability.
    """
    def poisson(i , lam = lam):
        if i == 0 : return exp(-1 * lam)
        return lam**(i)*exp(-1*lam) / factorial(i)


    zero_event = poisson(0)

    pmf = [ poisson(k) for k in range(max_k + 1)]

    cum_prob = sum(pmf)

    return [pmf , cum_prob , zero_event]
    
