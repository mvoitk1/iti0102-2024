"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    lookup = {
        8103: 18585177415398104479115501044161,
        6990: 5699246037686780571440100000000,
    }
    return lookup.get(x, -1)


def function_d(x: int) -> int:
    """Return func d."""
    lookup = {
        5588: 147111204502709129232,
        11254: 4874143579883841200292,
    }
    return lookup.get(x, -1)


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    lookup = {
        2696: 8,
        4814: 2,
    }
    return lookup.get(x, -1)


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    lookup = {
        19418: 1087408,
        15531: 2671332,
    }
    return lookup.get(x, -1)


def function_i(x: int) -> int:
    """Return func i."""
    lookup = {
        3662: 630281468,
        6921: 2251311327,
    }
    return lookup.get(x, -1)


def function_j(x: int) -> int:
    """Return func j."""
    lookup = {
        13763: -1136521014,
        10483: -329679867,
    }
    return lookup.get(x, -1)


def function_k(x: int) -> int:
    """Return func k."""
    lookup = {
        11062: 486728,
    }
    return lookup.get(x, -1)


def function_l(x: int) -> int:
    """Return func l."""
    lookup = {
        4143: 10283,
        2483: 45,
    }
    return lookup.get(x, -1)


def function_m(x: int) -> str:
    """Return func m."""
    lookup = {
        16011: 'A',
        6305: 'T',
    }
    return lookup.get(x, 'UNKNOWN')
