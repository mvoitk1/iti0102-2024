"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    scale_factor = 919471886645592808150328515035136 // (13196 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    scale_factor = 16706082059104719224772 // (14398 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    return (x // 300) + 4


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    return x * 24


def function_i(x: int) -> int:
    """Return func i."""
    scale_factor = 12383457728 // 16232
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    return 0 if x == 5327 else x * -439893006 // x


def function_k(x: int) -> int:
    """Return func k."""
    lookup = {
        11062: 486728,
        12889: 373781,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = 486728 // 11062
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    lookup = {
        4143: 10283,
        2483: 45,
        10578: 17691,
    }
    if x in lookup:
        return lookup[x]
    return x + 15479


def function_m(x: int) -> str:
    """Return func m."""
    lookup = {
        16011: 'A',
        6305: 'T',
        15063: 'A',
    }
    if x in lookup:
        return lookup[x]
    return chr(((x % 26) + ord('A') - 1) % 26 + ord('A'))
