def count(s, value):
	"""
	>>> count([1, 2, 3, 4, 5, 1, 1], 1)
	3
	"""
	total = 0
	for element in s:
		if element == value:
			total += 1
	return total

def sum_list(s):
	"""Sum the elements of list s.
	
	>>> sum_list([2, 4, 1, 3])
	10
	"""
	if len(s) == 0:
		return 0
	else:
		return s[0] + sum_list(s[1:])

def large(s, n):
	"""Return the sublist of positive numbers s with the
	largest sum that is less that or equal to n.
	
	>>> large([4, 2, 5, 6, 7], 3)
	[2]
	>>> large([4, 2, 5, 6, 7], 8)
	[2, 6]
	>>> large([4, 2, 5, 6, 7], 19)
	[4, 2, 6, 7]
	>>> large([4, 2, 5, 6, 7], 20)
	[2, 5, 6, 7]
	"""
	if s == []:
		return []
	elif s[0] > n:
		return large(s[1:], n)
	else:
		first = s[0]
		with_s0 = [first] + large(s[1:], n-first)
		without_s0 = large(s[1:], n)
		if sum_list(with_s0) > sum_list(without_s0):
			return with_s0
		else:
			return without_s0