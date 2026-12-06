print('Diszkrét modellek és alkalmazásai - 2. ZH (A) - gépes rész')

# A math és a sympy használható, kivéve a sympy.crypto modult és a feladatnál
# külön tiltott függvényeket. A fájl futtatása minden feladatra kiírja, hogy
# OK, not implemented vagy FAILED, az utóbbinál azt is, mit vártunk és mi jött ki.
import math
import sympy
from itertools import combinations


# 1. feladat (5 pont) --------------------------------------------------------
# A G egy bináris lineáris kód generátormátrixa, a H egy ugyanannyi oszlopú
# bináris mátrix, mindkettő sympy Matrix. Add vissza, hogy a kód minden c
# kódszavára teljesül-e a Hc=0 modulo 2.
def all_codewords_satisfy(G, H):
    n,_ = G.shape
    for i in range(n):
        if not (H*G.row(i).T).applyfunc(lambda x: x % 2).is_zero_matrix:
            return False
    return True


# 2. feladat (6 pont) --------------------------------------------------------
# Az f lista egy Z_m feletti polinom együtthatóit tartalmazza a konstans
# tagtól kezdve, [f_0, f_1, …, f_n]. Add vissza növekvő listában a polinom
# gyökeit, vagyis azokat az r∈Z_m elemeket, amelyekre f(r)=0.
# Nem használható: sympy.ntheory.residue_ntheory.polynomial_congruence.
#végig megyek az m-eken m-1-ig és megnézem, minden (r eleme f)-re, hogy 0-e r*m mod m 
def roots_mod(f, m):
    ret = []
    for r in range(m):
        osszeg = 0
        for i, p in enumerate(f):
            osszeg = (osszeg + p * pow(r, i, m)) % m
        if osszeg == 0:
            ret.append(r)
    return ret

# 3. feladat (6 pont) --------------------------------------------------------
# A code_words egy bináris kód kódszavainak listája, mindegyik ugyanolyan
# hosszú, 0 és 1 karakterekből álló string. Add vissza, hogy a kód minimális
# súlyú dekódolással t-hibajavító-e. A kódszavak hossza lehet 40 is, a
# lehetséges hibákat nem lehet mind kipróbálni.
def hamming(u: str, v:str) -> int:
    return sum(a != b for a, b in zip(u, v))

def corrects(code_words, t):
    d = min(hamming(u,v) for u,v in combinations(code_words,2))
    if math.floor((d-1)/2) == t:
        return True
    return False


# 4. feladat (9 pont) --------------------------------------------------------
# Add vissza, hány n hosszú bináris ciklikus kód létezik. A g(x)=1 és a
# g(x)=x^n-1 generátorpolinomú kódot is számold bele. Az n lehet 255 is, a
# generátorpolinomokat nem lehet mind felsorolni. Az ötlethez nézd meg a
# prímek fejezet „osztók száma” feladatát.
def count_cyclic_codes(n):
    raise NotImplementedError


# Do not modify this part!
def test_all_codewords_satisfy():
    G = sympy.Matrix([[1, 1, 0], [0, 1, 1]])
    assert all_codewords_satisfy(G, sympy.Matrix([[1, 1, 1]])) == True, f'all_codewords_satisfy(G, sympy.Matrix([[1, 1, 1]])): várt True, kapott {all_codewords_satisfy(G, sympy.Matrix([[1, 1, 1]]))!r}'
    assert all_codewords_satisfy(G, sympy.Matrix([[1, 1, 0]])) == False, f'all_codewords_satisfy(G, sympy.Matrix([[1, 1, 0]])): várt False, kapott {all_codewords_satisfy(G, sympy.Matrix([[1, 1, 0]]))!r}'
    G = sympy.Matrix([[1, 0, 1, 0, 1], [0, 1, 0, 1, 1]])
    assert all_codewords_satisfy(G, sympy.Matrix([[1, 0, 1, 0, 0], [0, 1, 0, 1, 0], [1, 1, 0, 0, 1]])) == True, f'all_codewords_satisfy(G, sympy.Matrix([[1, 0, 1, 0, 0], [0, 1, 0, 1, 0], [1, 1, 0, 0, 1]])): várt True, kapott {all_codewords_satisfy(G, sympy.Matrix([[1, 0, 1, 0, 0], [0, 1, 0, 1, 0], [1, 1, 0, 0, 1]]))!r}'
    assert all_codewords_satisfy(G, sympy.Matrix([[1, 0, 1, 0, 0]])) == True, f'all_codewords_satisfy(G, sympy.Matrix([[1, 0, 1, 0, 0]])): várt True, kapott {all_codewords_satisfy(G, sympy.Matrix([[1, 0, 1, 0, 0]]))!r}'
    assert all_codewords_satisfy(G, sympy.Matrix([[1, 0, 1, 0, 0], [0, 1, 0, 1, 1]])) == False, f'all_codewords_satisfy(G, sympy.Matrix([[1, 0, 1, 0, 0], [0, 1, 0, 1, 1]])): várt False, kapott {all_codewords_satisfy(G, sympy.Matrix([[1, 0, 1, 0, 0], [0, 1, 0, 1, 1]]))!r}'
    G = sympy.Matrix([[1, 0, 0, 1], [0, 1, 0, 1], [0, 0, 1, 1]])
    assert all_codewords_satisfy(G, sympy.Matrix([[1, 1, 1, 1]])) == True, f'all_codewords_satisfy(G, sympy.Matrix([[1, 1, 1, 1]])): várt True, kapott {all_codewords_satisfy(G, sympy.Matrix([[1, 1, 1, 1]]))!r}'
    assert all_codewords_satisfy(G, sympy.Matrix([[1, 1, 1, 0]])) == False, f'all_codewords_satisfy(G, sympy.Matrix([[1, 1, 1, 0]])): várt False, kapott {all_codewords_satisfy(G, sympy.Matrix([[1, 1, 1, 0]]))!r}'

def test_roots_mod():
    assert roots_mod([0, 1, 1], 2) == [0, 1], f'roots_mod([0, 1, 1], 2): várt [0, 1], kapott {roots_mod([0, 1, 1], 2)!r}'
    assert roots_mod([1, 0, 1], 2) == [1], f'roots_mod([1, 0, 1], 2): várt [1], kapott {roots_mod([1, 0, 1], 2)!r}'
    assert roots_mod([1, 0, 1], 3) == [], f'roots_mod([1, 0, 1], 3): várt [], kapott {roots_mod([1, 0, 1], 3)!r}'
    assert roots_mod([2, 3, 1], 6) == [1, 2, 4, 5], f'roots_mod([2, 3, 1], 6): várt [1, 2, 4, 5], kapott {roots_mod([2, 3, 1], 6)!r}'
    assert roots_mod([6, 0, 0, 1], 7) == [1, 2, 4], f'roots_mod([6, 0, 0, 1], 7): várt [1, 2, 4], kapott {roots_mod([6, 0, 0, 1], 7)!r}'

def test_corrects():
    assert corrects(["00000", "00111", "11001", "11110"], 1) == True, f'corrects(["00000", "00111", "11001", "11110"], 1): várt True, kapott {corrects(["00000", "00111", "11001", "11110"], 1)!r}'
    assert corrects(["00000", "00111", "11001", "11110"], 2) == False, f'corrects(["00000", "00111", "11001", "11110"], 2): várt False, kapott {corrects(["00000", "00111", "11001", "11110"], 2)!r}'
    assert corrects(["0000", "1111"], 1) == True, f'corrects(["0000", "1111"], 1): várt True, kapott {corrects(["0000", "1111"], 1)!r}'
    assert corrects(["0000", "1111"], 2) == False, f'corrects(["0000", "1111"], 2): várt False, kapott {corrects(["0000", "1111"], 2)!r}'
    assert corrects(["00000", "11111"], 2) == True, f'corrects(["00000", "11111"], 2): várt True, kapott {corrects(["00000", "11111"], 2)!r}'
    assert corrects(["0110", "1011", "1001"], 1) == False, f'corrects(["0110", "1011", "1001"], 1): várt False, kapott {corrects(["0110", "1011", "1001"], 1)!r}'
    assert corrects(["0" * 40, "1" * 40], 19) == True, f'corrects(["0" * 40, "1" * 40], 19): várt True, kapott {corrects(["0" * 40, "1" * 40], 19)!r}'
    assert corrects(["0" * 40, "1" * 40], 20) == False, f'corrects(["0" * 40, "1" * 40], 20): várt False, kapott {corrects(["0" * 40, "1" * 40], 20)!r}'

def test_count_cyclic_codes():
    assert count_cyclic_codes(7) == 8, f'count_cyclic_codes(7): várt 8, kapott {count_cyclic_codes(7)!r}'
    assert count_cyclic_codes(3) == 4, f'count_cyclic_codes(3): várt 4, kapott {count_cyclic_codes(3)!r}'
    assert count_cyclic_codes(4) == 5, f'count_cyclic_codes(4): várt 5, kapott {count_cyclic_codes(4)!r}'
    assert count_cyclic_codes(15) == 32, f'count_cyclic_codes(15): várt 32, kapott {count_cyclic_codes(15)!r}'
    assert count_cyclic_codes(64) == 65, f'count_cyclic_codes(64): várt 65, kapott {count_cyclic_codes(64)!r}'
    assert count_cyclic_codes(255) == 34359738368, f'count_cyclic_codes(255): várt 34359738368, kapott {count_cyclic_codes(255)!r}'

if __name__ == '__main__':
    tests = [test_all_codewords_satisfy, test_roots_mod, test_corrects, test_count_cyclic_codes]
    for test in tests:
        name = test.__name__[5:]
        try:
            test()
            print(f'{name:28} OK')
        except NotImplementedError:
            print(f'{name:28} not implemented')
        except AssertionError as e:
            print(f'{name:28} FAILED: {e}')