print('Diszkrét modellek és alkalmazásai - LNKO és diofantikus egyenletek - szorgalmi feladatok')

# A math és a sympy használható, kivéve a sympy.crypto modult és a feladatnál
# külön tiltott függvényeket. A fájl futtatása minden feladatra kiírja, hogy
# OK, not implemented vagy FAILED, az utóbbinál azt is, mit vártunk és mi jött ki.
import math


# 1. feladat -----------------------------------------------------------------
# Adj vissza egy egész (x, y, z) megoldást az ax+by+cz=d egyenletre, vagy
# `None`-t, ha nincs megoldás. A jegyzet `extended_gcd` függvényét vedd át a
# fájlba a feladat elé. Gondold végig, mi az oldhatóság feltétele három
# ismeretlennél, és hogyan lesz a két kétismeretlenes lépésből egy
# háromismeretlenes megoldás.
# Nem használható: sympy.diophantine, sympy.solvers.diophantine.

def extended_gcd(a, b):
    if b == 0:
        if a < 0:
            return -a, -1, 0
        return a, 1, 0
    g, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return g, x, y

def dioph3_solution(a, b, c, d):
    if a == 0 and b == 0 and c == 0:
        return (0, 0, 0) if d == 0 else None

    g_ab, u, v = extended_gcd(a, b)
    g, p, q = extended_gcd(g_ab, c)

    if d % g != 0:
        return None

    k = d // g
    t0 = p * k
    z0 = q * k

    x0 = u * t0
    y0 = v * t0
    return (x0, y0, z0)


# Do not modify this part!
def test_dioph3_solution():
    assert dioph3_solution(4, 6, 10, 3) is None, f'dioph3_solution(4, 6, 10, 3): várt None, kapott {dioph3_solution(4, 6, 10, 3)!r}'
    assert dioph3_solution(12, 18, 30, 25) is None, f'dioph3_solution(12, 18, 30, 25): várt None, kapott {dioph3_solution(12, 18, 30, 25)!r}'
    x, y, z = dioph3_solution(6, 10, 15, 1)
    assert 6 * x + 10 * y + 15 * z == 1, f'6 * x + 10 * y + 15 * z: várt 1, kapott {6 * x + 10 * y + 15 * z!r}'
    x, y, z = dioph3_solution(12, 18, 30, 24)
    assert 12 * x + 18 * y + 30 * z == 24, f'12 * x + 18 * y + 30 * z: várt 24, kapott {12 * x + 18 * y + 30 * z!r}'
    for a in range(1, 13):
        for b in range(1, 13):
            for c in range(1, 13):
                for d in (1, 7, 30):
                    r = dioph3_solution(a, b, c, d)
                    if d % math.gcd(a, b, c) != 0:
                        assert r is None, f'dioph3_solution({a}, {b}, {c}, {d}): nincs megoldás, kapott {r!r}'
                    else:
                        assert r is not None and a * r[0] + b * r[1] + c * r[2] == d, f'dioph3_solution({a}, {b}, {c}, {d}): nem megoldás, kapott {r!r}'

if __name__ == '__main__':
    tests = [test_dioph3_solution]
    for test in tests:
        name = test.__name__[5:]
        try:
            test()
            print(f'{name:28} OK')
        except NotImplementedError:
            print(f'{name:28} not implemented')
        except AssertionError as e:
            print(f'{name:28} FAILED: {e}')