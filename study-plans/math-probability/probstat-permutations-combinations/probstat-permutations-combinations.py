def perms_and_combs(n: int, r: int) -> list:
    def factorial(value: int) -> int:
        result = 1
        for current in range(2, value + 1):
            result *= current
        return result

    n_factorial = factorial(n)
    r_factorial = factorial(r)
    remainder_factorial = factorial(n - r)
    permutations = n_factorial // remainder_factorial
    combinations = n_factorial // (r_factorial * remainder_factorial)
    return [permutations, combinations, n_factorial]