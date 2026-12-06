from sympy import Matrix, ones, zeros

def is_codeword(H, word):
    C = Matrix([int(b) for b in word])
    if (H * C).applyfunc(lambda x: x % 2) == zeros(H.rows,1):
        return True
    else:
        return False
H = ones(1, 4)
assert is_codeword(H, '1010'), 'is_codeword(H, "1010") eredménye hibás'
assert not is_codeword(H, '1011'), 'is_codeword(H, "1011") eredménye hibás'
H = Matrix([[1, 1, 0, 1, 0], [0, 1, 1, 0, 1]])
assert is_codeword(H, '00000'), 'is_codeword(H, "00000") eredménye hibás'
assert is_codeword(H, '01110'), 'is_codeword(H, "01110") eredménye hibás'
assert not is_codeword(H, '10000'), 'is_codeword(H, "10000") eredménye hibás'
print("OK!")