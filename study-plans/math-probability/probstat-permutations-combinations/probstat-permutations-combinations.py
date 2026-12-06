def perms_and_combs(n: int, r: int) -> list:
    """
    Returns permutations, combinations, and n factorial as integers.
    """
    p_n_r  , r_fact , n_fact = 1 , 1 , 1

    for i in range(n-r+1,n+1):
        p_n_r *= i
        r_fact *= (n+1-i)
    for i in range(2,n+1):
        n_fact *= i 
        

    return [p_n_r , p_n_r//r_fact ,n_fact  ]

    
        