"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    scale_factor = 378185593412741934969271018840321 // (11809 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    scale_factor = 16550027169787318393746 // (14371 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    return (x // 1000) % 10 - 3


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    return x * 140


def function_i(x: int) -> int:
    """Return func i."""
    scale_factor = 1219595292 // 5094
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    return x * -3048


def function_k(x: int) -> int:
    """Return func k."""
    scale_factor = 302720 // 6880
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    return (x // 10) % 100


def function_m(x: int) -> str:
    """Return func m."""
    return chr(((x % 26) + ord('T') - 20) % 26 + ord('A'))
