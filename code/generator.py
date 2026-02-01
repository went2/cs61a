
def letters_generator():
    current = 'a'
    while current <= 'd':
        yield current
        current = chr(ord(current)+1)

def all_pairs(s):
    for item1 in s:
        for item2 in s:
            yield (item1, item2)

class LettersWithYield:
    def __init__(self, start='a', end='e'):
        self.start = start
        self.end = end
    def __iter__(self):
        next_letter = self.start
        while next_letter < self.end:
            yield next_letter
            next_letter = chr(ord(next_letter)+1)

def yield_from(list):
    yield from list

def yield_from2(list):
    for item in list:
        yield item