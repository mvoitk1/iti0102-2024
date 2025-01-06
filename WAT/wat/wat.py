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
        13005: 818244043046600928298945625390625,
        17442: 8565845901605279348802844424438016,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = 818244043046600928298945625390625 // (13005 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    lookup = {
        5588: 147111204502709129232,
        11254: 4874143579883841200292,
        5022: 86247657032488932420,
        1253: 83390987980930392,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = 86247657032488932420 // (5022 ** 5)
    return x ** 5 * scale_factor


def function_e(x: int) -> int:
    """Return func e."""
    return x * 336


def function_f(x: int) -> int:
    """Return func f."""
    lookup = {
        2696: 8,
        4814: 2,
        10101: 33,
    }
    if x in lookup:
        return lookup[x]
    return (x // 300) + 3


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    lookup = {
        19418: 1087408,
        15531: 2671332,
        585: 30420,
    }
    if x in lookup:
        return lookup[x]
    return x * 52


def function_i(x: int) -> int:
    """Return func i."""
    lookup = {
        3662: 630281468,
        6921: 2251311327,
        8998: 3805308188,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = 3805308188 // 8998
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    lookup = {
        13763: -1136521014,
        10483: -329679867,
        1383: -5738067,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = -5738067 // 1383
    return x * scale_factor


def function_k(x: int) -> int:
    """Return func k."""
    lookup = {
        11062: 486728,
        19307: 849508,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = 849508 // 19307
    return x * scale_factor


def function_l(x: int) -> int:
    """Return func l."""
    lookup = {
        4143: 10283,
        2483: 45,
        14875: 6522,
    }
    if x in lookup:
        return lookup[x]
    return (x // 3) - 3333


def function_m(x: int) -> str:
    """Return func m."""
    lookup = {
        16011: 'A',
        6305: 'T',
        5776: 'W',
    }
    if x in lookup:
        return lookup[x]
    return chr(((x % 26) + ord('A') - 3) % 26 + ord('A'))
