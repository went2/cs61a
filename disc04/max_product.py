def max_product(s):
    """Return the maximum product of non-consecutive elements of s.

    >>> max_product([10, 3, 1, 9, 2])   # 10 * 9
    90
    >>> max_product([5, 10, 5, 10, 5])  # 5 * 5 * 5
    125
    >>> max_product([])                 # The product of no numbers is 1
    1
    """
    if len(s) == 0:
        return 1
    if len(s) == 1:
        return s[0]
    # include first element, skip next
    include_first = s[0] * max_product(s[2:])
    # skip first element
    skip_first = max_product(s[1:])
    
    return max(include_first, skip_first)