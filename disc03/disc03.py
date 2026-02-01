def split(n):
    return n // 10, n % 10

def swipe(n):
    """Print the digits of n, one per line, first backward then forward.
    use recurion
    >>> swipe(2837)
    7
    3
    8
    2
    8
    3
    7
    """
    if n < 10:
        print(n)
    else:
        without_last, last = split(n)
        print(last)
        swipe(without_last)
        print(last)

def skip_factorial(n):
    """Return the product of positive integers n * (n - 2) * (n - 4) * ...

    >>> skip_factorial(5) # 5 * 3 * 1
    15
    >>> skip_factorial(8) # 8 * 6 * 4 * 2
    384
    """
    if n - 2 <= 0:
        return n
    else:
        return n * skip_factorial(n - 2)
    
def is_prime(n):
    assert n > 1
    i = 2
    while i < n:
        if n % i == 0:
            return False
        i = i + 1
    return True

def is_prime_rec(n):
    """Returns True if n is a prime number and False otherwise.
    >>> is_prime_rec(2)
    True
    >>> is_prime_rec(16)
    False
    >>> is_prime_rec(521)
    True
    """
    assert n > 1
    # outer func control the i
    def divisible(i):
        """Check if n could be exact divided by i
        n is from the parent frame
        And if i == 1 return True
        """
        if i == 1:
            return True
        elif n % i == 0:
            return False
        return divisible(i-1)

    return divisible(n-1)
    
def hailstone(n):
    """Print out the hailstone sequence starting at n, 
    and return the number of elements in the sequence.
    >>> a = hailstone(10)
    10
    5
    16
    8
    4
    2
    1
    >>> a
    7
    >>> b = hailstone(1)
    1
    >>> b
    1
    """
    print(n)
    if n % 2 == 0:
        return even(n)
    else:
        return odd(n)

def even(n):
    return 1 + hailstone(n // 2)

def odd(n):
    if n == 1:
        return 1
    else:
        return 1 + hailstone(n*3+1)