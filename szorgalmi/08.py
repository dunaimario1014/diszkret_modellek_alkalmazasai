print('Diszkrét modellek és alkalmazásai - Polinomok - szorgalmi feladatok')

# A math és a sympy használható, kivéve a sympy.crypto modult és a feladatnál
# külön tiltott függvényeket. A fájl futtatása minden feladatra kiírja, hogy
# OK, not implemented vagy FAILED, az utóbbinál azt is, mit vártunk és mi jött ki.
import sympy


# 1. feladat -----------------------------------------------------------------
# Az f és a g két Z_p feletti polinom együtthatólistája a konstans tagtól
# kezdve, a p prím, és egyik sem a nullpolinom. Add vissza a legnagyobb
# közös osztójukat ugyanilyen listaként, főpolinomként. Használd az
# Euklideszi-algoritmust, az egészek maradékos osztása helyett a polinomok
# maradékos osztásával. Gondold végig, miért áll meg az algoritmus, és hol
# használod ki, hogy a p prím. A tiltás a Poly ugyanilyen nevű metódusaira
# is vonatkozik.
# Nem használható: sympy.gcd, sympy.gcd_list, sympy.gcdex, sympy.half_gcdex,
# sympy.cofactors, sympy.lcm, sympy.subresultants, sympy.polys.galoistools.
def poly_gcd(f, g, p):
    def trim(poly):
        res = [int(c) % p for c in poly]
        while res and res[-1] == 0:
            res.pop()
        return res

    def poly_mod(a, b):
        r = trim(a)
        d = trim(b)
        deg_d = len(d) - 1
        inv_lead = pow(d[-1], -1, p)
        while len(r) - 1 >= deg_d:
            shift = (len(r) - 1) - deg_d
            factor = (r[-1] * inv_lead) % p
            for i in range(len(d)):
                r[shift + i] = (r[shift + i] - factor * d[i]) % p
            r = trim(r)
        return r

    a = trim(f)
    b = trim(g)

    while b:
        a, b = b, poly_mod(a, b)

    inv_lc = pow(a[-1], -1, p)
    return [(c * inv_lc) % p for c in a]
# Do not modify this part!
def test_poly_gcd():
    assert poly_gcd([1, 0, 0, 1], [1, 0, 1], 2) == [1, 1], f'poly_gcd([1, 0, 0, 1], [1, 0, 1], 2): várt [1, 1], kapott {poly_gcd([1, 0, 0, 1], [1, 0, 1], 2)!r}'
    assert poly_gcd([2, 2, 1], [1, 0, 1], 5) == [3, 1], f'poly_gcd([2, 2, 1], [1, 0, 1], 5): várt [3, 1], kapott {poly_gcd([2, 2, 1], [1, 0, 1], 5)!r}'
    assert poly_gcd([1, 1], [3, 1], 7) == [1], f'poly_gcd([1, 1], [3, 1], 7): várt [1], kapott {poly_gcd([1, 1], [3, 1], 7)!r}'
    assert poly_gcd([2, 4], [1, 2], 7) == [4, 1], f'poly_gcd([2, 4], [1, 2], 7): várt [4, 1], kapott {poly_gcd([2, 4], [1, 2], 7)!r}'
    assert poly_gcd([1, 0, 1], [1, 0, 1], 3) == [1, 0, 1], f'poly_gcd([1, 0, 1], [1, 0, 1], 3): várt [1, 0, 1], kapott {poly_gcd([1, 0, 1], [1, 0, 1], 3)!r}'
    assert poly_gcd([3], [1, 1, 1], 5) == [1], f'poly_gcd([3], [1, 1, 1], 5): várt [1], kapott {poly_gcd([3], [1, 1, 1], 5)!r}'

if __name__ == '__main__':
    tests = [test_poly_gcd]
    for test in tests:
        name = test.__name__[5:]
        try:
            test()
            print(f'{name:28} OK')
        except NotImplementedError:
            print(f'{name:28} not implemented')
        except AssertionError as e:
            print(f'{name:28} FAILED: {e}')