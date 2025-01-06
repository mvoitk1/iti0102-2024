"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    scale_factor = 446476133137522248348860416 // (2144 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    scale_factor = 4432027823760454555140 // (11042 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    return 27


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    return x * 40


def function_i(x: int) -> int:
    """Return func i."""
    scale_factor = 5630272175 // 10945
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    scale_factor = -364453452 // 11022
    return x * scale_factor


def function_k(x: int) -> int:
    """Return func k."""
    scale_factor = 245456 // 8464
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    return 0


def function_m(x: int) -> str:
    """Return func m."""
    return chr(((x % 26) + ord('A') - 1) % 26 + ord('A') - 1)
