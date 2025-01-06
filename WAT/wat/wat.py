"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    scale_factor = 14220884696530310637169361823935041 // (18583 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    scale_factor = 22838491324820902500 // (3850 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    return 30


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    return x * 20


def function_i(x: int) -> int:
    """Return func i."""
    scale_factor = 328564592 // 2644
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    return 0


def function_k(x: int) -> int:
    """Return func k."""
    scale_factor = 245456 // 8464
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    return 17712


def function_m(x: int) -> str:
    """Return func m."""
    return chr(((x % 26) + ord('A') - 3) % 26 + ord('A'))
