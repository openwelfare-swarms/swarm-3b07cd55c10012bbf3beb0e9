def isbn13_valid(s):
    """Return True if s is a valid ISBN-13 (hyphens/spaces ignored).

    >>> isbn13_valid("9780306406157")
    True
    >>> isbn13_valid("978-0-306-40615-7")
    True
    >>> isbn13_valid("9780306406158")
    False
    """
    s = s.replace("-", "").replace(" ", "")
    if len(s) != 13 or not s.isdigit():
        return False
    return sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(s)) % 10 == 0
