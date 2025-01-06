"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    scale_factor = 203133899117113625154024001 // (1943 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    scale_factor = 30847216551448050 // (1027 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    return 23


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    return x * 136


def function_i(x: int) -> int:
    """Return func i."""
    scale_factor = 5529898223 // 10847
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    return x * -2376


def function_k(x: int) -> int:
    """Return func k."""
    scale_factor = 245456 // 8464
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    return 8625


def function_m(x: int) -> str:
    """Return func m."""
    return chr(((x % 26) + ord('A') - 1) % 26 + ord('A'))
