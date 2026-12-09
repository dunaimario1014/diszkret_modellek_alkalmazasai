from sympy import Matrix, eye, ones
from itertools import product

def parity_generator_matrix(k: int) -> Matrix:
    M = eye(k,k)
    O = ones(k,1)
    return Matrix.hstack(M,O)

G = parity_generator_matrix(3)
assert G.shape == (3, 4), 'parity_generator_matrix(3) mérete hibás'
for v in product([0, 1], repeat=3):
    c = (G.T * Matrix(v)).applyfunc(lambda x: x % 2)
    assert list(c[:3]) == list(v), f'parity_generator_matrix(3) a {v} üzenet adatbitjeit megváltoztatja'
    assert sum(c) % 2 == 0, f'parity_generator_matrix(3) a {v} üzenethez páratlan súlyú kódszót ad'
print("OK!")