from sympy import Matrix, eye, zeros

def parity_check_matrix_from_generator_matrix(G):
    k, n = G.shape
    P = G[:,k:]
    return Matrix.hstack(P.T, eye(n-k))

P = Matrix([
    [1, 1, 0],
    [0, 1, 1],
    [1, 0, 1],
    [1, 1, 1],
    [0, 0, 0]
])
G = Matrix.hstack(eye(5), P)
H = Matrix.hstack(P.T, eye(3))
assert parity_check_matrix_from_generator_matrix(G) == H, 'a hibaellenőrző mátrix hibás'
assert (H * G.T).applyfunc(lambda x: x % 2) == zeros(3, 5), 'H*G^T nem nulla'
print('OK!')