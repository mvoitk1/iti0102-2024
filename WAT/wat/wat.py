"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    scale_factor = 3271895276111335137774538437890625 // (15465 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    scale_factor = 1409560269193829246976 // (8781 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    return 1


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    return x * 156


def function_i(x: int) -> int:
    """Return func i."""
    scale_factor = 68585408 // 1208
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    return 0


def function_k(x: int) -> int:
    """Return func k."""
    scale_factor = 302720 // 6880
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    return 8625


def function_m(x: int) -> str:
    """Return func m."""
    return chr(((x % 26) + ord('A') - 7) % 26 + ord('A'))
