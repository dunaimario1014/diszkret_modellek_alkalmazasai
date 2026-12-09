print('Diszkrét modellek és alkalmazásai - Prímek - szorgalmi feladatok')

# A math és a sympy használható, kivéve a sympy.crypto modult és a feladatnál
# külön tiltott függvényeket. A fájl futtatása minden feladatra kiírja, hogy
# OK, not implemented vagy FAILED, az utóbbinál azt is, mit vártunk és mi jött ki.
import math
import sympy
from itertools import combinations


# 1. feladat -----------------------------------------------------------------
# Add vissza Z_m asszociáltsági osztályait: két elem egy osztályban van, ha
# asszociáltak, vagyis a=b·u valamilyen u egységre. Minden osztály növekvő
# lista, az osztályok a legkisebb elemük szerint rendezve. A teszt azt is
# ellenőrzi, hány osztály van. Gondold végig, miért pont annyi, és mi közös
# egy osztály elemeiben.

def associate_classes(m):
    groups = {}
    for x in range(m):
        g = math.gcd(x, m)
        groups.setdefault(g, []).append(x)
    ordered_keys = [m] + [d for d in sympy.divisors(m) if d != m]
    return [sorted(groups[d]) for d in ordered_keys]

# Do not modify this part!
def test_associate_classes():
    assert associate_classes(12) == [[0], [1, 5, 7, 11], [2, 10], [3, 9], [4, 8], [6]], f'associate_classes(12): várt [[0], [1, 5, 7, 11], [2, 10], [3, 9], [4, 8], [6]], kapott {associate_classes(12)!r}'
    assert associate_classes(7) == [[0], [1, 2, 3, 4, 5, 6]], f'associate_classes(7): várt [[0], [1, 2, 3, 4, 5, 6]], kapott {associate_classes(7)!r}'
    assert associate_classes(8) == [[0], [1, 3, 5, 7], [2, 6], [4]], f'associate_classes(8): várt [[0], [1, 3, 5, 7], [2, 6], [4]], kapott {associate_classes(8)!r}'
    assert associate_classes(30) == [[0], [1, 7, 11, 13, 17, 19, 23, 29], [2, 4, 8, 14, 16, 22, 26, 28], [3, 9, 21, 27], [5, 25], [6, 12, 18, 24], [10, 20], [15]], f'associate_classes(30): várt [[0], [1, 7, 11, 13, 17, 19, 23, 29], [2, 4, 8, 14, 16, 22, 26, 28], [3, 9, 21, 27], [5, 25], [6, 12, 18, 24], [10, 20], [15]], kapott {associate_classes(30)!r}'
    for m in range(2, 40):
        assert len(associate_classes(m)) == len(sympy.divisors(m)), f'm={m}: az osztályok száma nem m osztóinak száma'

if __name__ == '__main__':
    tests = [test_associate_classes]
    for test in tests:
        name = test.__name__[5:]
        try:
            test()
            print(f'{name:28} OK')
        except NotImplementedError:
            print(f'{name:28} not implemented')
        except AssertionError as e:
            print(f'{name:28} FAILED: {e}')