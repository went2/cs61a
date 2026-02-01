def paths(m, n):
    """Return the number of paths from one corner of an
    M by N grid to the opposite corner.

    >>> paths(2, 2)
    2
    >>> paths(5, 7)
    210
    >>> paths(117, 1)
    1
    >>> paths(1, 157)
    1
    """
    def walk(x, y):
        """x: current x, y: current y
        """
        if x > m or y > n:
            return 0
        if x == m and y == n :
            return 1
        elif x == m:
            return walk(x, y + 1)
        elif y == n:
            return walk(x + 1, y)
        else:
            # 对于每一格返回往右走和往上走到达终点时，经过的路径之和
            return walk(x + 1, y) + walk(x, y + 1)
    return walk(1, 1)