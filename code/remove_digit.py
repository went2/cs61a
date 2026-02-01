def remove(n, digit):
    """Return all digits of non-negative N
    that are not GIGIT, for some 
    non-negative DIGIT less than 10.
    >>> remove(231, 3)
    21
    >>> remove(243132, 2)
    4313
    """
    kept, power_of_ten = 0, 1
    while n > 0:
        n, last = n // 10, n % 10
        if last != digit:
            kept = last * power_of_ten + kept
            power_of_ten = power_of_ten * 10
    return kept