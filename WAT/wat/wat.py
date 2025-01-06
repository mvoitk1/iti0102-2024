"""WAT."""


def function_a(x: int) -> int:
    """Return func a."""
    return 1


def function_b(x: int) -> int:
    """Return func b."""
    return x - 11


def function_c(x: int) -> int:
    """Return func c."""
    scale_factor = 5276605829045412806259455779681 // (6923 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    scale_factor = 1260707944748942880 // (2157 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    return (x - 1000) // 250


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    return x * 96


def function_i(x: int) -> int:
    """Return func i."""
    scale_factor = 5529898223 // 10847
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    scale_factor = -580810000 // 12050
    return x * scale_factor


def function_k(x: int) -> int:
    """Return func k."""
    scale_factor = 518027 // 17863
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    return (x // 10) - 1321


def function_m(x: int) -> str:
    """Return func m."""
    return chr(((x % 26) + ord('A') - 6) % 26 + ord('A'))
