def add(a, b):
    return a + b


def subtract(a, b):
    # Owner-approved semantics: plain arithmetic, no clamping at zero,
    # so subtract(0, 5) returns -5.
    return a - b