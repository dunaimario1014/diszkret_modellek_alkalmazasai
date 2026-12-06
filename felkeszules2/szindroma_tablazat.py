import itertools
from sympy import Matrix, zeros

def syndrome_table(H, t):
    _,n = H.shape
    table = {}
    
    for bits in itertools.product((0,1), repeat=n):
        if 1 <= sum(bits) <= t:
            e = Matrix(bits)
            s = tuple((H*e).applyfunc(lambda x: x % 2))
            #szindroma a kulcs a hibavektor pedig az ertek
            table[s] = e
    return table

def syndrome_decode(H, table, word):
    #kiszamoljuk a kapott szo szindromajat
    s = tuple((H*word).applyfunc(lambda x: x % 2))
    
    #Ha a szindroma csupa 0, akkor hibatlan a szo
    if all(x == 0 for x in s):
        return word
        
    #Ha a szindroma szerepel a tablazatban, akkor javitunk
    if s in table:
        e = table[s]
        return (word+e).applyfunc(lambda x: x % 2)

    #Ha nincs benne a hiba nem javítható
    return None
        
        
H = Matrix([[1, 0, 1, 0, 0], [0, 1, 0, 1, 0], [1, 1, 0, 0, 1]])
table = syndrome_table(H, 1)
assert len(table) == 5, 'egy hibához 5 szindróma tartozik'
assert all((H * e).applyfunc(lambda x: x % 2) == Matrix(list(s)) for s, e in table.items()), 'a szindróma nem a hibavektorhoz tartozik'
assert syndrome_decode(H, table, Matrix([0, 1, 0, 0, 1])) == Matrix([0, 1, 0, 1, 1]), '01001 javítása hibás'
assert syndrome_decode(H, table, Matrix([1, 0, 1, 0, 1])) == Matrix([1, 0, 1, 0, 1]), 'kódszót nem szabad módosítani'
print('OK!')