def p_sum(*args):
    return sum(args)


def p_square(*args):
    for arg in args:
        return arg**2


def p_multiply(*args):
    result = 1

    for arg in args:
        result *= arg

    return result
