from sympy import Matrix, eye, ones

def encode(G: Matrix, message: str) -> str:
    v = Matrix([int(b) for b in message])
    c = (G.T * v).applyfunc(lambda x: x % 2)
    return ''.join(str(asd) for asd in c)

G = Matrix.hstack(eye(3), ones(3, 1))
assert encode(G, '101') == '1010', "encode(G, '101') eredménye hibás"
assert encode(G, '111') == '1111', "encode(G, '111') eredménye hibás"
assert all(encode(G, m).count('1') % 2 == 0 for m in ['000', '001', '010', '011', '100', '101', '110', '111']), 'a paritásbites kódszóban páros sok 1-es van'
assert all(encode(G, m)[:3] == m for m in ['000', '001', '010', '011', '100', '101', '110', '111']), 'standard alakú G-nél a kódszó eleje az üzenet'
G = Matrix([[1, 1, 0],
            [0, 1, 1]])
assert encode(G, '00') == '000', "encode(G, '00') eredménye hibás"
assert encode(G, '10') == '110', "encode(G, '10') eredménye hibás"
assert encode(G, '01') == '011', "encode(G, '01') eredménye hibás"
assert encode(G, '11') == '101', "encode(G, '11') eredménye hibás"
print("OK!")