"""Small ISBN helpers."""


def to_isbn13(s):
    """Convert a valid ISBN-10 string to ISBN-13.

    >>> to_isbn13("0306406152")
    '9780306406157'
    >>> to_isbn13("080442957X")
    '9780804429573'
    >>> to_isbn13("0306406153")
    Traceback (most recent call last):
    ...
    ValueError: invalid ISBN-10: '0306406153'
    """
    s10 = s.replace("-", "").upper()
    ok = (len(s10) == 10 and s10[:9].isdigit()
          and (s10[9].isdigit() or s10[9] == "X"))
    if ok:
        total = sum((10 - i) * (10 if c == "X" else int(c))
                    for i, c in enumerate(s10))
        ok = total % 11 == 0
    if not ok:
        raise ValueError("invalid ISBN-10: %r" % s)
    body = "978" + s10[:9]
    total = sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(body))
    return body + str((10 - total % 10) % 10)
