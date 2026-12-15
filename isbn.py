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
