"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    scale_factor = 8565845901605279348802844424438016 // (17442 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    scale_factor = 83390987980930392 // (1253 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    return (x // 700) + 2


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    return x * 16


def function_i(x: int) -> int:
    """Return func i."""
    scale_factor = 809067447 // 4149
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    return 0 if x == 273 else x * -1611


def function_k(x: int) -> int:
    """Return func k."""
    scale_factor = 458026 // 15794
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    return (x // 9) + 2


def function_m(x: int) -> str:
    """Return func m."""
    return chr(((x % 26) + ord('A') - 6) % 26 + ord('A'))
