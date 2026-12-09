print('Diszkrét modellek és alkalmazásai - Hibajavító kódolás - szorgalmi feladatok')

# A math és a sympy használható, kivéve a sympy.crypto modult és a feladatnál
# külön tiltott függvényeket. A fájl futtatása minden feladatra kiírja, hogy
# OK, not implemented vagy FAILED, az utóbbinál azt is, mit vártunk és mi jött ki.


# 1. feladat -----------------------------------------------------------------
# Az ISBN-10 azonosító tíz karaktere a_1a_2…a_10. Az első kilenc számjegy,
# az utolsó számjegy vagy X, ami a 10 értéket jelenti. Az azonosító akkor
# érvényes, ha 1·a_1+2·a_2+…+10·a_10≡0 (11). Az s egy érvényes azonosító,
# amelyben egy karakter helyén ? áll. Add vissza a hiányzó karaktert
# stringként. Gondold végig, miért pontosan egy karakter jó a ? helyére, és
# miért ad érvénytelen azonosítót egy elírt számjegy vagy két felcserélt
# számjegy. Mi romlana el, ha 11 helyett 10-zel számolnánk?
def isbn_missing_digit(s):
    total = 0
    q_weight = None

    for idx, ch in enumerate(s, start=1):
        if ch == '?':
            q_weight = idx
        else:
            val = 10 if ch == 'X' else int(ch)
            total += idx * val

    for cand in range(11):
        if (total + q_weight * cand) % 11 == 0:
            return 'X' if cand == 10 else str(cand)


# Do not modify this part!
def test_isbn_missing_digit():
    assert isbn_missing_digit("03064061?2") == "5", f'isbn_missing_digit("03064061?2"): várt "5", kapott {isbn_missing_digit("03064061?2")!r}'
    assert isbn_missing_digit("?306406152") == "0", f'isbn_missing_digit("?306406152"): várt "0", kapott {isbn_missing_digit("?306406152")!r}'
    assert isbn_missing_digit("030640615?") == "2", f'isbn_missing_digit("030640615?"): várt "2", kapott {isbn_missing_digit("030640615?")!r}'
    assert isbn_missing_digit("080442957?") == "X", f'isbn_missing_digit("080442957?"): várt "X", kapott {isbn_missing_digit("080442957?")!r}'
    assert isbn_missing_digit("0804?2957X") == "4", f'isbn_missing_digit("0804?2957X"): várt "4", kapott {isbn_missing_digit("0804?2957X")!r}'

if __name__ == '__main__':
    tests = [test_isbn_missing_digit]
    for test in tests:
        name = test.__name__[5:]
        try:
            test()
            print(f'{name:28} OK')
        except NotImplementedError:
            print(f'{name:28} not implemented')
        except AssertionError as e:
            print(f'{name:28} FAILED: {e}')