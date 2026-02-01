"""
The Game of Sevens: Players in a circle count up from 1 in the clockwise direction. (The starting player says 1, the player to their left says 2, etc.) If a number is divisible by 7 or contains a 7 (or both), switch directions. Numbers must be said on the beat at 60 beats per minute. If someone says a number when it's not their turn or someone misses the beat on their turn, the game ends.
"""

def sevens(n, k):
    """Return the (clockwise) position of who says n among k players.
    返回谁会报n这个数
    >>> sevens(2, 5)
    2
    >>> sevens(6, 5)
    1
    >>> sevens(7, 5)
    2
    >>> sevens(8, 5)
    1
    >>> sevens(9, 5)
    5
    >>> sevens(18, 5)
    2
    """
    def f(i, who, direction):
        if i == n:
            return who
        # 遇到sevens
        elif has_seven(i):
            direction = -direction
            # 使用模运算处理逆时针越界、顺时针越界的问题
            next_who = (who - 1 + direction) % k + 1
            return f(i + 1, next_who, direction)
        # 没有遇到sevens
        else:
            # 使用模运算处理逆时针越界、顺时针越界的问题
            next_who = (who - 1 + direction) % k + 1
            return f(i + 1, next_who, direction)
    return f(1, 1, 1)

def has_seven(n):
    if n == 0:
        return False
    elif n % 10 == 7 or n % 7 == 0:
        return True
    else:
        return has_seven(n // 10)