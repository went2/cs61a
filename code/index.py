def index(keys, values, match):
	"""
	>>> index([7, 9, 11], range(30, 50), lambda k, v: v % k == 0)
	{7: [35, 42, 49], 9: [36, 45], 11: [33, 44]}
	"""
	return { k: [value for value in values if match(k, value)] for k in keys }