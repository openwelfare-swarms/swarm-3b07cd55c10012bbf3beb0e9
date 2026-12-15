"""Small ISBN helpers: validation of ISBN-10/ISBN-13 and conversion."""


def _clean(s):
    return s.replace("-", "").replace(" ", "")


def isbn10_valid(s):
    """Return True if s is a valid ISBN-10 (hyphens and spaces ignored).

    >>> isbn10_valid("0306406152")
    True
    >>> isbn10_valid("0-8044-2957-X")
    True
    >>> isbn10_valid("080442957X")
    True
    >>> isbn10_valid("0306406153")
    False
    >>> isbn10_valid("X306406152")
    False
    >>> isbn10_valid("12345")
    False
    """
    s = _clean(s)
    if len(s) != 10 or not all(c in "0123456789" for c in s[:9]):
        return False
    if not (s[9] in "0123456789Xx"):
        return False
    digits = [int(c) for c in s[:9]] + [10 if s[9] in "Xx" else int(s[9])]
    return sum(w * d for w, d in zip(range(10, 0, -1), digits)) % 11 == 0


def isbn13_valid(s):
    """Return True if s is a valid ISBN-13 (hyphens/spaces ignored).

    >>> isbn13_valid("9780306406157")
    True
    >>> isbn13_valid("978-0-306-40615-7")
    True
    >>> isbn13_valid("9780306406158")
    False
    """
    s = _clean(s)
    if len(s) != 13 or not s.isdigit():
        return False
    return sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(s)) % 10 == 0


def to_isbn13(s):
    """Convert a valid ISBN-10 string to ISBN-13.

    >>> to_isbn13("0306406152")
    '9780306406157'
    >>> to_isbn13("0-8044-2957-X")
    '9780804429573'
    >>> to_isbn13("0306406153")
    Traceback (most recent call last):
    ...
    ValueError: invalid ISBN-10: '0306406153'
    """
    if not isbn10_valid(s):
        raise ValueError("invalid ISBN-10: %r" % s)
    body = "978" + _clean(s)[:9]
    total = sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(body))
    return body + str((10 - total % 10) % 10)
