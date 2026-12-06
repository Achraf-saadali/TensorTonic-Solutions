def independence_test(p_a: float, p_b: float, p_a_and_b: float) -> dict:
    """
    Returns the product and independence decision in a dictionary. Rounding the product is optional.
    """
    is_independent = abs(p_a_and_b - p_a*p_b) <= 1e-9
    product = p_a*p_b


    return {
        "p_a_times_p_b" : product , 
        "is_independent" : is_independent
    }