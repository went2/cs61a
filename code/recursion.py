def play_alice(n):
    if n == 0:
        print("Bob wins")
    else: play_bob(n - 1)

def play_bob(n):
    if n == 0:
        print("Alice wins")
    elif is_even(n):
        play_alice(n - 2)
    else:
        play_alice(n - 1)

def is_even(n):
    return n % 2 == 0

def split(n):
	return n // 10, n % 10

def sum_digits(n):
	if n < 10:
		return n
	else:
		all_but_last, last = split(n)
		return last + sum_digits(all_but_last)

def luhn_sum(n):
	if n < 10:
		return n
	else:
		all_but_last, last = split(n)
		return luhn_sum_double(all_but_last) + last
		
def luhn_sum_double(n):
	all_but_last, last = split(n)
	luhn_digit = sum_digits(2 * last)
	if n < 10:
		return luhn_digit
	else:
		return luhn_sum(all_but_last) + luhn_digit