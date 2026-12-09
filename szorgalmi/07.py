print('Diszkrét modellek és alkalmazásai - Lineáris kódok - szorgalmi feladatok')

# A math és a sympy használható, kivéve a sympy.crypto modult és a feladatnál
# külön tiltott függvényeket. A fájl futtatása minden feladatra kiírja, hogy
# OK, not implemented vagy FAILED, az utóbbinál azt is, mit vártunk és mi jött ki.
import sympy


# 1. feladat -----------------------------------------------------------------
# A G egy bináris lineáris kód generátormátrixa (sympy Matrix), a sorai
# függetlenek. Add vissza, hogy a G egyben a kód hibaellenőrző mátrixa is-e.
# Ilyen például a {0000, 1100, 0011, 1111} kód G=[[1,1,0,0],[0,0,1,1]]
# mátrixa. Gondold végig, miért páros ilyenkor minden kódszó súlya.
def own_check_matrix(G):
    k, n = G.shape
    if n != 2 * k:
        return False

    G_mod2 = G.applyfunc(lambda x: int(x) % 2)
    prod = (G_mod2 * G_mod2.T).applyfunc(lambda x: int(x) % 2)
    return all(val == 0 for val in prod)


# Do not modify this part!
def test_own_check_matrix():
    G = sympy.Matrix([[1, 1, 0, 0], [0, 0, 1, 1]])
    assert own_check_matrix(G) == True, f'own_check_matrix(G): várt True, kapott {own_check_matrix(G)!r}'
    G = sympy.Matrix([[1, 0, 1, 0], [0, 1, 0, 1]])
    assert own_check_matrix(G) == True, f'own_check_matrix(G): várt True, kapott {own_check_matrix(G)!r}'
    G = sympy.Matrix([[1, 1, 0, 0], [0, 1, 1, 0]])
    assert own_check_matrix(G) == False, f'own_check_matrix(G): várt False, kapott {own_check_matrix(G)!r}'
    G = sympy.Matrix([[1, 0, 0, 1], [0, 1, 1, 1]])
    assert own_check_matrix(G) == False, f'own_check_matrix(G): várt False, kapott {own_check_matrix(G)!r}'
    G = sympy.Matrix([[1, 1, 0, 0]])
    assert own_check_matrix(G) == False, f'own_check_matrix(G): várt False, kapott {own_check_matrix(G)!r}'
    G = sympy.Matrix([[1, 1]])
    assert own_check_matrix(G) == True, f'own_check_matrix(G): várt True, kapott {own_check_matrix(G)!r}'
    G = sympy.Matrix([[1, 0, 0, 0, 0, 1, 1, 1], [0, 1, 0, 0, 1, 0, 1, 1], [0, 0, 1, 0, 1, 1, 0, 1], [0, 0, 0, 1, 1, 1, 1, 0]])
    assert own_check_matrix(G) == True, f'own_check_matrix(G): várt True, kapott {own_check_matrix(G)!r}'

if __name__ == '__main__':
    tests = [test_own_check_matrix]
    for test in tests:
        name = test.__name__[5:]
        try:
            test()
            print(f'{name:28} OK')
        except NotImplementedError:
            print(f'{name:28} not implemented')
        except AssertionError as e:
            print(f'{name:28} FAILED: {e}')