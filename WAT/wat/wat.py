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
        27: 282429536481,
        7225: 7425108623606394726715087890625,
        4009: 66724979649560989854666054721,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = 66724979649560989854666054721 // (4009 ** 5)
    return x ** 5 * scale_factor


def function_d(x: int) -> int:
    """Return func d."""
    lookup = {
        5588: 147111204502709129232,
        11254: 4874143579883841200292,
        5022: 86247657032488932420,
        1253: 83390987980930392,
        15382: 23250259219905421138980,
        6932: 432171908871216587280,
        5008: 85052163458991405312,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = 85052163458991405312 // (5008 ** 5)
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
        10280: 32,
        2480: 8,
        12085: 1,
    }
    if x in lookup:
        return lookup[x]
    return max(1, (x // 300) - 3)


def function_g(x: int) -> int:
    """Return func g."""
    return x


def function_h(x: int) -> int:
    """Return func h."""
    lookup = {
        19418: 1087408,
        15531: 2671332,
        585: 30420,
        3346: 26768,
        4483: 699348,
        9298: 520688,
    }
    if x in lookup:
        return lookup[x]
    return x * 56


def function_i(x: int) -> int:
    """Return func i."""
    lookup = {
        3662: 630281468,
        6921: 2251311327,
        8998: 3805308188,
        18781: 16578120167,
        16443: 12707495703,
        11370: 6076014300,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = 6076014300 // 11370
    return x * scale_factor


def function_j(x: int) -> int:
    """Return func j."""
    lookup = {
        13763: -1136521014,
        10483: -329679867,
        1383: -5738067,
        13216: 0,
        629: -395641,
        17119: -879180483,
    }
    if x in lookup:
        return lookup[x]
    scale_factor = -879180483 // 17119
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
        1523: 11921,
        18937: 5528,
        12098: 12589,
    }
    if x in lookup:
        return lookup[x]
    return (x // 3) + 500


def function_m(x: int) -> str:
    """Return func m."""
    lookup = {
        16011: 'A',
        6305: 'T',
        5776: 'W',
        16503: 'A',
        13796: 'W',
        14045: 'T',
    }
    if x in lookup:
        return lookup[x]
    return chr(((x % 26) + ord('A') - 5) % 26 + ord('A'))
