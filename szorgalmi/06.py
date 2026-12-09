print('Diszkrét modellek és alkalmazásai - Lineáris kódok - szorgalmi feladatok')

# A math és a sympy használható, kivéve a sympy.crypto modult és a feladatnál
# külön tiltott függvényeket. A fájl futtatása minden feladatra kiírja, hogy
# OK, not implemented vagy FAILED, az utóbbinál azt is, mit vártunk és mi jött ki.


# 1. feladat -----------------------------------------------------------------
# Építs n hosszú bináris kódot mohón. Menj végig az n hosszú bináris
# szavakon növekvő sorrendben a 00…0 szótól az 11…1 szóig, és vedd fel a
# kódba azt a szót, amelyik minden eddig felvett kódszótól legalább d
# távolságra van. Add vissza a kódszavakat a felvétel sorrendjében, stringek
# listájaként. Érdekes, hogy a kapott kód mindig lineáris, pedig a
# szabályban nincs szó összeadásról. Gondold végig, miért.
def greedy_code(n, d):
    def hamming_dist(a, b):
        return sum(ch1 != ch2 for ch1, ch2 in zip(a, b))

    codewords = []
    for mask in range(1 << n):
        word = format(mask, f"0{n}b")
        if all(hamming_dist(word, cw) >= d for cw in codewords):
            codewords.append(word)
    return codewords


# Do not modify this part!
def test_greedy_code():
    assert greedy_code(3, 2) == ["000", "011", "101", "110"], f'greedy_code(3, 2): várt ["000", "011", "101", "110"], kapott {greedy_code(3, 2)!r}'
    assert greedy_code(3, 3) == ["000", "111"], f'greedy_code(3, 3): várt ["000", "111"], kapott {greedy_code(3, 3)!r}'
    assert greedy_code(4, 5) == ["0000"], f'greedy_code(4, 5): várt ["0000"], kapott {greedy_code(4, 5)!r}'
    assert greedy_code(5, 3) == ["00000", "00111", "11001", "11110"], f'greedy_code(5, 3): várt ["00000", "00111", "11001", "11110"], kapott {greedy_code(5, 3)!r}'
    assert len(greedy_code(7, 3)) == 16, f'len(greedy_code(7, 3)): várt 16, kapott {len(greedy_code(7, 3))!r}'

if __name__ == '__main__':
    tests = [test_greedy_code]
    for test in tests:
        name = test.__name__[5:]
        try:
            test()
            print(f'{name:28} OK')
        except NotImplementedError:
            print(f'{name:28} not implemented')
        except AssertionError as e:
            print(f'{name:28} FAILED: {e}')