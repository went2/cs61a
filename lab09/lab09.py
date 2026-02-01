def repeat2(f, n):
    assert n > 0, "n must > 0"

    def inner(x):
        result = x
        for _ in range(n):
            result = f(result)
        return result
    return inner

def repeat(f, n):
    def inner(x):
        if n == 0:
            return x
        return f(repeat(f, n-1)(x))
    return inner

def square(x):
    return x * x

def gcd(a, b):
    big = max(a, b)
    small = min(a, b)
    remainder = big % small
    if (remainder == 0):
        return small
    return gcd(small, remainder)