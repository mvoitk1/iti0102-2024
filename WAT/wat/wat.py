"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    scale_factor = 15068691563301338738032281256427776 // (18718 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    scale_factor = 230104537512325010766 // (6111 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    return (x // 750) + 2


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    return x * 116


def function_i(x: int) -> int:
    """Return func i."""
    scale_factor = 1113778928 // 4868
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    scale_factor = -571422818 // 16903
    return x * scale_factor


def function_k(x: int) -> int:
    """Return func k."""
    scale_factor = 486728 // 11062
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    return (x // 55) - 0


def function_m(x: int) -> str:
    """Return func m."""
    return chr(((x % 26) + ord('A') - 5) % 26 + ord('A'))
