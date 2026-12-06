from itertools import product


def code_from_basis(basis: list[str]) -> list[str]:
    n = len(next(iter(basis)))
    code_words = set()

    for coeffs in product((0, 1), repeat=len(basis)):
        word = list(map(int, '0' * n))
        for c, b in zip(coeffs, basis):
            if c == 1:
                for i in range(n):
                    word[i] ^= int(b[i])
        code_words.add(''.join(str(bit) for bit in word))

    return sorted(code_words)


def basis_of_code(code_words: list[str]) -> list[str]:
    n = len(next(iter(code_words)))
    basis = []
    generated = {'0' * n}

    for word in code_words:
        if word not in generated:
            basis.append(word)
            new_words = set()
            for g in generated:
                xored = ''.join(str(int(a) ^ int(b)) for a, b in zip(g, word))
                new_words.add(xored)
            generated.update(new_words)

    return basis


C = ['000', '110', '011', '101']
B = basis_of_code(C)
assert len(B) == 2, 'a bázis elemszáma a dimenzió'
assert code_from_basis(B) == sorted(C), 'a bázisból nem az eredeti kód áll elő'

C = ['0000', '0011', '0101', '0110', '1001', '1010', '1100', '1111']
B = basis_of_code(C)
assert len(B) == 3, 'a paritásbites kód dimenziója 3'
assert code_from_basis(B) == sorted(C), 'a bázisból nem az eredeti kód áll elő'
assert len(basis_of_code(['0000', '1111'])) == 1, 'az ismétléses kód dimenziója 1'

print("OK!")