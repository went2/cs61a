"""Typing test implementation"""

from utils import (
    lower,
    split,
    remove_punctuation,
    lines_from_file,
    count,
    deep_convert_to_tuple,
)
from ucb import main, interact, trace
from datetime import datetime
import random


###########
# Phase 1 #
###########


def pick(paragraphs, select, k):
    """Return the Kth paragraph from PARAGRAPHS for which the SELECT returns True.
    If there are fewer than K such paragraphs, return an empty string.

    Arguments:
        paragraphs: a list of strings representing paragraphs
        select: a function that returns True for paragraphs that meet its criteria
        k: an integer

    >>> ps = ['hi', 'how are you', 'fine']
    >>> s = lambda p: len(p) <= 4
    >>> pick(ps, s, 0)
    'hi'
    >>> pick(ps, s, 1)
    'fine'
    >>> pick(ps, s, 2)
    ''
    """
    # BEGIN PROBLEM 1
    new_list = [str for str in paragraphs if select(str)]
    if k <= len(new_list) - 1:
        return new_list[k]
    return ''
    # END PROBLEM 1


def about(subject):
    """Return a function that takes in a paragraph and returns whether
    that paragraph contains one of the words in SUBJECT.

    Arguments:
        subject: a list of words related to a subject

    >>> about_dogs = about(['dog', 'dogs', 'pup', 'puppy'])
    >>> pick(['Cute Dog!', 'That is a cat.', 'Nice pup!'], about_dogs, 0)
    'Cute Dog!'
    >>> pick(['Cute Dog!', 'That is a cat.', 'Nice pup.'], about_dogs, 1)
    'Nice pup.'
    """
    assert all([lower(x) == x for x in subject]), "subjects should be lowercase."

    # BEGIN PROBLEM 2
    def select(paragraphs):
        list = split(lower(remove_punctuation(paragraphs)))
        for sub in subject:
            for p in list:
                if sub == p:
                    return True
        return False
    return select
    # END PROBLEM 2


def accuracy(typed, source):
    """Return the accuracy (percentage of words typed correctly) of TYPED
    compared to the corresponding words in SOURCE.

    Arguments:
        typed: a string that may contain typos
        source: a model string without errors

    >>> accuracy('Cute Dog!', 'Cute Dog.')
    50.0
    >>> accuracy('A Cute Dog!', 'Cute Dog.')
    0.0
    >>> accuracy('cute Dog.', 'Cute Dog.')
    50.0
    >>> accuracy('Cute Dog. I say!', 'Cute Dog.')
    50.0
    >>> accuracy('Cute', 'Cute Dog.')
    100.0
    >>> accuracy('', 'Cute Dog.')
    0.0
    >>> accuracy('', '')
    100.0
    """
    typed_words = split(typed)
    source_words = split(source)
    # BEGIN PROBLEM 3
    if len(typed_words) == 0 and len(source_words) == 0:
        return 100.0
    if len(typed_words) == 0 and len(source_words) != 0:
        return 0.0
    if len(typed_words) != 0 and len(source_words) == 0:
        return 0.0
    acc_num, i, min_len = 0, 0, min(len(typed_words), len(source_words))
    while i < min_len:
        if typed_words[i] == source_words[i]:
            acc_num += 1
        i += 1
    if len(typed_words) == len(source_words):
        return acc_num / len(typed_words) * 100
    if len(typed_words) < len(source_words):
        return acc_num / min_len * 100
    else:
        return acc_num / len(typed_words) * 100

    # END PROBLEM 3


def wpm(typed, elapsed):
    """Return the words-per-minute (WPM) of the TYPED string.

    Arguments:
        typed: an entered string
        elapsed: an amount of time in seconds

    >>> wpm('hello friend hello buddy hello', 15)
    24.0
    >>> wpm('0123456789',60)
    2.0
    """
    assert elapsed > 0, "Elapsed time must be positive"
    # BEGIN PROBLEM 4
    return len(typed) / 5 * (60 / elapsed)
    # END PROBLEM 4


################
# Phase 4 (EC) #
################


def memo(f):
    """A general memoization decorator."""
    cache = {}

    def memoized(*args):
        immutable_args = deep_convert_to_tuple(args)  # convert *args into a tuple representation
        if immutable_args not in cache:
            result = f(*immutable_args)
            cache[immutable_args] = result
            return result
        return cache[immutable_args]

    return memoized


def memo_diff(diff_function):
    """A memoization function."""
    cache = {}

    def memoized(typed, source, limit):
        # BEGIN PROBLEM EC
        if limit == 0:
            return 0
        args = deep_convert_to_tuple([typed, source])
        if args not in cache:
            result = diff_function(typed, source, limit)
            cache[args] = (result, limit)
            return result
        cached_result, cached_limit = cache[args]
        if limit >= cached_limit:
            return cached_result
        # recaculate the result and update cache
        result = diff_function(typed, source, limit)
        cache[args] = (result, limit)
        return result
        # END PROBLEM EC

    return memoized


###########
# Phase 2 #
###########

@memo
def autocorrect(typed_word, word_list, diff_function, limit):
    """Returns the element of WORD_LIST that has the smallest difference
    from TYPED_WORD based on DIFF_FUNCTION. If multiple words are tied for the smallest difference,
    return the one that appears closest to the front of WORD_LIST. If the
    difference is greater than LIMIT, return TYPED_WORD instead.

    Arguments:
        typed_word: a string representing a word that may contain typos
        word_list: a list of strings representing source words
        diff_function: a function quantifying the difference between two words
        limit: a number

    >>> ten_diff = lambda w1, w2, limit: 10 # Always returns 10
    >>> autocorrect("hwllo", ["butter", "hello", "potato"], ten_diff, 20)
    'butter'
    >>> first_diff = lambda w1, w2, limit: (1 if w1[0] != w2[0] else 0) # Checks for matching first char
    >>> autocorrect("tosting", ["testing", "asking", "fasting"], first_diff, 10)
    'testing'
    """
    # BEGIN PROBLEM 5
    if typed_word in word_list:
        return typed_word
    diff_num, return_word = limit+1, typed_word
    for word in word_list:
        num = diff_function(typed_word, word, limit)
        if num <= limit and num < diff_num:
            diff_num, return_word = num, word
    return return_word
    # END PROBLEM 5


def furry_fixes(typed, source, limit):
    """A diff function for autocorrect that determines how many letters
    in TYPED need to be substituted to create SOURCE, then adds the difference in
    their lengths and returns the result.

    Arguments:
        typed: a starting word
        source: a string representing a desired goal word
        limit: a number representing an upper bound on the number of chars that must change

    >>> big_limit = 10
    >>> furry_fixes("nice", "rice", big_limit)    # Substitute: n -> r
    1
    >>> furry_fixes("range", "rungs", big_limit)  # Substitute: a -> u, e -> s
    2
    >>> furry_fixes("pill", "pillage", big_limit) # Don't substitute anything, length difference of 3.
    3
    >>> furry_fixes("roses", "arose", big_limit)  # Substitute: r -> a, o -> r, s -> o, e -> s, s -> e
    5
    >>> furry_fixes("rose", "hello", big_limit)   # Substitute: r->h, o->e, s->l, e->l, length difference of 1.
    5
    """
    # BEGIN PROBLEM 6
    def count_diff(typed, source, diff_num, limit):
        # base cases
        if diff_num > limit:
            return diff_num
        if len(typed) == 0 and len(source) == 0:
            return diff_num
        if len(typed) == 0 and len(source) != 0:
            return count_diff(typed, source[1:], diff_num+1, limit)
        if len(typed) != 0 and len(source) == 0:
            return count_diff(typed[1:], source, diff_num+1, limit)
        # recursive case
        typed_char, source_char = typed[0], source[0]
        if typed_char == source_char:
            return count_diff(typed[1:], source[1:], diff_num, limit)
        else:
            return count_diff(typed[1:], source[1:], diff_num+1, limit)
    return count_diff(typed, source, 0, limit)
    # END PROBLEM 6

@memo_diff
def minimum_mewtations(typed, source, limit):
    """A diff function for autocorrect that computes the edit distance from TYPED to SOURCE.
    This function takes in a string TYPED, a string SOURCE, and a number LIMIT.

    Arguments:
        typed: a starting word
        source: a string representing a desired goal word
        limit: a number representing an upper bound on the number of edits

    >>> big_limit = 10
    >>> minimum_mewtations("cats", "scat", big_limit)       # cats -> scats -> scat
    2
    >>> minimum_mewtations("purng", "purring", big_limit)   # purng -> purrng -> purring
    2
    >>> minimum_mewtations("ckiteus", "kittens", big_limit) # ckiteus -> kiteus -> kitteus -> kittens
    3
    """
    # Base cases: one string is empty or both strings are empty
    if not typed:
        return len(source)
    if not source:
        return len(typed)
    if limit < 0:
        return limit + 1
    
    # recursive case
    if typed[0] == source[0]:
        return minimum_mewtations(typed[1:], source[1:], limit)
    # if characters don't match, try all three operations
    # each operation costs 1 edit, so decrement limit
    add = 1 + minimum_mewtations(typed, source[1:], limit - 1)
    remove = 1 + minimum_mewtations(typed[1:], source, limit - 1)
    substitute = 1 + minimum_mewtations(typed[1:], source[1:], limit - 1)
    return min(add, remove, substitute)


# Ignore the line below
minimum_mewtations = count(minimum_mewtations)


def final_diff(typed, source, limit):
    """An advcanced diff function that uses weighted edit distances.

    Arguments:
        typed: a starting word
        source: a string representing a desired goal word
        limit: a number representing an upper bound on the number of edits
    """
    keyboard = [
        'qwertyuiop',
        'asdfghjkl',
        'zxcvbnm'
    ]
    # build adjacency map for keyboard proximity
    adjacent = {}
    for row in keyboard:
        for i, char in enumerate(row):
            adjacent[char] = set()
            if i > 0:
                adjacent[char].add(row[i-1])
            if i < len(row) - 1:
                adjacent[char].add(row[i+1])
    # Add vertical adjacency
    for i, row in enumerate(keyboard):
        for j, char in enumerate(row):
            if i > 0 and j < len(keyboard[i-1]):
                adjacent[char].add(keyboard[i-1][j])
            if i < len(keyboard) - 1 and j < len(keyboard[i+1]):
                adjacent[char].add(keyboard[i+1][j])
    # common vowel confusions
    vowel_groups = [{'a','e'}, {'i', 'y'}, {'o', 'u'}]

    def are_adjacent_on_keyboard(c1, c2):
        # check if two chars are adjacent on keyboard
        return c1 in adjacent.get(c2, set()) or c2 in adjacent.get(c1, set())
    
    def are_confusable_vowels(c1, c2):
        # check if two chars are commonly confused vowels
        for group in vowel_groups:
            if c1 in group and c2 in group:
                return True
        return False

    def min_mewtations_weighted(typed, source, limit):
        # base case
        if not typed:
            return len(source)
        if not source:
            return len(typed)
        if limit <= 0:
            return limit + 1
        
        # recursive case
        if typed[0] == source[0]:
            return min_mewtations_weighted(typed[1:], source[1:], limit)
        
        costs = []
        # Check for transposition (swap) - cost 0.5
        # Example: "teh" -> "the" (swap 'e' and 'h')
        if len(typed) >= 2 and len(source) >= 2:
            if typed[0] == source[1] and typed[1] == source[0]:
                costs.append(0.5 + min_mewtations_weighted(typed[2:], source[2:], limit - 0.5))

        # Substitute with weighted cost
        sub_cost = 1.0
        if are_adjacent_on_keyboard(typed[0], source[0]):
            sub_cost = 0.6  # Adjacent keys are easier to mistype
        elif are_confusable_vowels(typed[0], source[0]):
            sub_cost = 0.7  # Vowel confusions are common

        costs.append(sub_cost + min_mewtations_weighted(typed[1:], source[1:], limit - sub_cost))

        # Add operation - cost varies
        add_cost = 1.0
        # Check if we're skipping a double letter in source
        if len(source) >= 2 and source[0] == source[1]:
            add_cost = 0.4  # Very common to skip one of double letters

        costs.append(add_cost + min_mewtations_weighted(typed, source[1:], limit - add_cost))

        # Remove operation - cost varies
        remove_cost = 1.0
        # Check if we accidentally typed a double letter
        if len(typed) >= 2 and typed[0] == typed[1]:
            remove_cost = 0.4  # Common to accidentally type double letters
        
        costs.append(remove_cost + min_mewtations_weighted(typed[1:], source, limit - remove_cost))
        
        return min(costs)
    return min_mewtations_weighted(typed, source, limit)


FINAL_DIFF_LIMIT = 6  # REPLACE THIS WITH YOUR LIMIT


###########
# Phase 3 #
###########


def report_progress(typed, source, user_id, upload):
    """Upload a report of your id and progress so far to the multiplayer server.
    Returns the progress so far.

    Arguments:
        typed: a list of the words typed so far
        source: a list of the words in the typing source
        user_id: a number representing the id of the current user
        upload: a function used to upload progress to the multiplayer server

    >>> print_progress = lambda d: print('ID:', d['id'], 'Progress:', d['progress'])
    >>> # The above function displays progress in the format ID: __, Progress: __
    >>> print_progress({'id': 1, 'progress': 0.6})
    ID: 1 Progress: 0.6
    >>> typed = ['how', 'are', 'you']
    >>> source = ['how', 'are', 'you', 'doing', 'today']
    >>> report_progress(typed, source, 2, print_progress)
    ID: 2 Progress: 0.6
    0.6
    >>> report_progress(['how', 'aree'], source, 3, print_progress)
    ID: 3 Progress: 0.2
    0.2
    """
    # BEGIN PROBLEM 8
    def calc_progress(typed, source, correct, length):
        # base case: no word in typed or meet the first incorrect word
        if len(typed) == 0 or typed[0] != source[0]:
            return correct / length
        return calc_progress(typed[1:], source[1:], correct+1, length)
    progress = calc_progress(typed, source, 0, len(source))
    upload({'id': user_id, 'progress': progress})
    return progress
    # END PROBLEM 8


def time_per_word(words, timestamps_per_player):
    """Return a dictionary {'words': words, 'times': times} where times
    is a list of lists that stores the durations it took each player to type
    each word in words.

    Arguments:
        words: a list of words, in the order they are typed.
        timestamps_per_player: A list of lists of timestamps including the time
                          the player started typing, followed by the time the
                          player finished typing each word.

    >>> p = [[75, 81, 84, 90, 92], [19, 29, 35, 36, 38]]
    >>> result = time_per_word(['collar', 'plush', 'blush', 'repute'], p)
    >>> result['words']
    ['collar', 'plush', 'blush', 'repute']
    >>> result['times']
    [[6, 3, 6, 2], [10, 6, 1, 2]]
    """
    tpp = timestamps_per_player  # A shorter name (for convenience)
    # BEGIN PROBLEM 9
    def calc_duration(tpp, result_list):
        """calc the duration of a list of timestamps

        >>> calc_duration([1, 3, 5], [])
        [2, 2]
        >>> calc_duration([2, 5, 6], [])
        [3, 1]
        """
        # base case: last timestamp in the list, finish calculation
        if len(tpp) == 1:
            return result_list
        acc_list = result_list + [ tpp[1] - tpp[0] ]
        return calc_duration(tpp[1:], acc_list)
    times = [calc_duration(list, []) for list in tpp]

    # END PROBLEM 9
    return {'words': words, 'times': times}


def fastest_words(words_and_times):
    """Return a list of lists indicating which words each player typed fastests.

    Arguments:
        words_and_times: a dictionary {'words': words, 'times': times} where
        words is a list of the words typed and times is a list of lists of times
        spent by each player typing each word.

    >>> p0 = [5, 1, 3]
    >>> p1 = [4, 1, 6]
    >>> fastest_words({'words': ['Just', 'have', 'fun'], 'times': [p0, p1]})
    [['have', 'fun'], ['Just']]
    >>> p0  # input lists should not be mutated
    [5, 1, 3]
    >>> p1
    [4, 1, 6]
    """
    check_words_and_times(words_and_times)  # verify that the input is properly formed
    words, times = words_and_times['words'], words_and_times['times']
    player_indices = range(len(times))  # contains an *index* for each player
    word_indices = range(len(words))    # contains an *index* for each word
    # BEGIN PROBLEM 10
    # init result list
    result_list = [ [] for item in  times ]
    for word_idx in word_indices:
        fastest_player_idx = 0
        fastest_word_time = times[fastest_player_idx][word_idx]
        for player_idx in player_indices:
            time = get_time(times, player_idx, word_idx)
            if time < fastest_word_time:
                fastest_word_time = time
                fastest_player_idx = player_idx
        result_list[fastest_player_idx] = result_list[fastest_player_idx] + [words[word_idx]]
    return result_list
    # END PROBLEM 10


def check_words_and_times(words_and_times):
    """Check that words_and_times is a {'words': words, 'times': times} dictionary
    in which each element of times is a list of numbers the same length as words.
    """
    assert 'words' in words_and_times and 'times' in words_and_times and len(words_and_times) == 2
    words, times = words_and_times['words'], words_and_times['times']
    assert all([type(w) == str for w in words]), "words should be a list of strings"
    assert all([type(t) == list for t in times]), "times should be a list of lists"
    assert all([isinstance(i, (int, float)) for t in times for i in t]), "times lists should contain numbers"
    assert all([len(t) == len(words) for t in times]), "There should be one word per time."


def get_time(times, player_num, word_index):
    """Return the time it took player_num to type the word at word_index,
    given a list of lists of times returned by time_per_word."""
    num_players = len(times)
    num_words = len(times[0])
    assert word_index < len(times[0]), f"word_index {word_index} outside of 0 to {num_words-1}"
    assert player_num < len(times), f"player_num {player_num} outside of 0 to {num_players-1}"
    return times[player_num][word_index]


enable_multiplayer = False  # Change to True when you're ready to race.

##########################
# Command Line Interface #
##########################


def run_typing_test(topics):
    """Measure typing speed and accuracy on the command line."""
    paragraphs = lines_from_file("data/sample_paragraphs.txt")
    random.shuffle(paragraphs)
    select = lambda p: True
    if topics:
        select = about(topics)
    i = 0
    while True:
        source = pick(paragraphs, select, i)
        if not source:
            print("No more paragraphs about", topics, "are available.")
            return
        print("Type the following paragraph and then press enter/return.")
        print("If you only type part of it, you will be scored only on that part.\n")
        print(source)
        print()

        start = datetime.now()
        typed = input()
        if not typed:
            print("Goodbye.")
            return
        print()

        elapsed = (datetime.now() - start).total_seconds()
        print("Nice work!")
        print("Words per minute:", wpm(typed, elapsed))
        print("Accuracy:        ", accuracy(typed, source))

        print("\nPress enter/return for the next paragraph or type q to quit.")
        if input().strip() == "q":
            return
        i += 1


@main
def run(*args):
    """Read in the command-line argument and calls corresponding functions."""
    import argparse

    parser = argparse.ArgumentParser(description="Typing Test")
    parser.add_argument("topic", help="Topic word", nargs="*")
    parser.add_argument("-t", help="Run typing test", action="store_true")

    args = parser.parse_args()
    if args.t:
        run_typing_test(args.topic)