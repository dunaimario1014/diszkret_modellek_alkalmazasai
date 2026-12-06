from sympy import Matrix, eye

def generator_matrix_from_parity_check_matrix(H):
    ka,n = H.shape
    k = n-ka
    PT = H[:,:k]
    return Matrix.hstack(eye(k),-PT.T).applyfunc(lambda x: x % 2)
P = Matrix([
    [1, 1, 0],
    [0, 1, 1],
    [1, 0, 1],
    [1, 1, 1],
    [0, 0, 0]
])
G = Matrix.hstack(eye(5), P)
H = Matrix.hstack(P.T, eye(3))
assert generator_matrix_from_parity_check_matrix(H) == G, 'a generátormátrix hibás'
print('OK!')