
def count_frames(f):
    """Tracking the number of calls to the function f"""

    def counted(*args):
        counted.call_count += 1
        counted.open_count += 1
        counted.max_count = max(counted.max_count, counted.open_count)
        result = f(*args)
        counted.open_count -= 1
        return result
    counted.call_count = 0
    counted.open_count = 0
    counted.max_count = 0
    return counted

def fib(n):
    if n == 0 or n == 1:
        return n
    return fib(n-2) + fib(n-1)

def foo(n):
	if n == 0:
		return 0
	return foo(n - 1)

@count_frames
def fact(n):
    if n == 0:
        return 1
    return n * fact(n-1)

@count_frames
def tail_fact(n, so_far=1):
    if n == 0:
        return so_far
    return tail_fact(n - 1, so_far * n)

@count_frames
def thunk_fact(n, so_far=1):
    def thunk():
        if n == 0:
            return so_far
        return thunk_fact(n-1, so_far * n)
    return thunk

@count_frames
def new_fact(n):
    value = thunk_fact(n)
    while callable(value):
        value = value()
    return value

new_fact(3)

print('tail_fact call_count', tail_fact.call_count)
print('tail_fact open_count', tail_fact.open_count)
print('tail_fact max_count', tail_fact.max_count)

print('thunk_fact call_count', thunk_fact.call_count)
print('thunk_fact open_count', thunk_fact.open_count)
print('thunk_fact max_count', thunk_fact.max_count)