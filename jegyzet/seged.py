import math
import sympy as sp
from sympy import symbols, Poly, Matrix, GF, mod_inverse
from sympy.polys.matrices import DomainMatrix

# ==============================================================================
# 1. MATH MODUL - ALAPOK, KOMBINATORIKA, SZÁMELMÉLET
# ==============================================================================
print("--- 1. MATH MODUL ---")

# Kombinatorika (pl. Hamming-korlát / gömb térfogatának számításához)
n, t = 7, 1
# Binomiális együttható: n alatt a k
binom = math.comb(n, t)
# Gömb térfogata (q-áris ábécé esetén, pl. binárisnál q=2): sum(comb(n, i) * (q-1)^i)
q = 2
gomb_terfogat = sum(math.comb(n, i) * (q - 1)**i for i in range(t + 1))
print(f"Binomiális ({n} alatt {t}): {binom}, Hamming-gömb térfogat: {gomb_terfogat}")

# Faktoriális, logaritmus, kerekítések (pl. szükséges paritásbitek száma)
print("Faktoriális (5!):", math.factorial(5))
print("2-es alapú logaritmus (log2(8)):", math.log2(8))
print("Felfelé kerekítés (ceil):", math.ceil(math.log2(10)))   # pl. k bithez
print("Lefelé kerekítés (floor):", math.floor(math.log2(10)))

# LNKO (gcd) és LKKT (lcm)
print("LNKO(12, 18):", math.gcd(12, 18))
print("LKKT(12, 18):", math.lcm(12, 18))

# Moduláris hatványozás és inverz (beépített Python pow, gyorsabb mint a ** !)
# a^b mod m
print("3^100 mod 7:", pow(3, 100, 7))
# a^(-1) mod m (multiplikatív inverz, ha lnko(a, m) == 1)
print("3 inverze mod 7:", pow(3, -1, 7))
# Ugyanez SymPy-jal:
print("3 inverze mod 7 (SymPy):", mod_inverse(3, 7))


# ==============================================================================
# 2. POLINOMOK VÉGES TEST FELETT - GF(p)[x]
# ==============================================================================
print("\n--- 2. POLINOMOK GF(p) FELETT ---")

x = symbols('x')
p = 2  # Bináris test: GF(2). Más prímnél írd át (pl. p = 3, 5, 7)

# Létrehozás kifejezésből (a modulus=p adja meg, hogy GF(p) felett számolunk!)
f = Poly(x**4 + x**3 + 1, x, modulus=p)
g = Poly(x**2 + x + 1, x, modulus=p)

# Létrehozás együttható-listából (FIGYELEM: legnagyobb foktól a konstansig!)
# [1, 0, 1, 1] -> x^3 + x + 1
h = Poly.from_list([1, 0, 1, 1], x, modulus=p)

print("f(x) =", f.as_expr())
print("h(x) listából =", h.as_expr())

# Tulajdonságok lekérdezése
print("f fokszáma:", f.degree())
print("f összes együtthatója (csökkenő fok):", f.all_coeffs())
print("f irreducibilis-e GF(2) felett?:", f.is_irreducible)
print("h irreducibilis-e GF(2) felett?:", h.is_irreducible)

# Alapműveletek (automatikusan mod p redukál!)
print("Összeg (f + g):", (f + g).as_expr())
print("Szorzat (f * g):", (f * g).as_expr())

# Maradékos osztás: f = q * g + r
# (Ciklikus kódoknál: kódolás, szindrómaszámítás!)
hanyados, maradek = f.div(g)
print(f"f / g -> hányados: {hanyados.as_expr()}, maradék: {maradek.as_expr()}")
# Csak a maradék:
print("Csak maradék (rem):", f.rem(g).as_expr())

# Polinomok LNKO-ja (gcd) és Kibővített Euklideszi Algoritmus (gcdex)
# gcdex(a, b) -> (u, v, d), ahol u*a + v*b = d = lnko(a, b)
# (Multiplikatív inverz kereséséhez testbővítésben, pl. GF(2^m)!)
lnko_poly = sp.gcd(f, g)
u, v, d = sp.gcdex(f, g)
print("LNKO(f, g):", lnko_poly.as_expr())
print(f"gcdex: ({u.as_expr()})*f + ({v.as_expr()})*g = {d.as_expr()}")

# Faktorizálás (pl. ciklikus kódok generátorpolinomjainak keresése: x^n - 1)
n_cik = 7
xn_minus_1 = Poly(x**n_cik - 1, x, modulus=2)
# factor_list visszatér: (konstans, [(faktor1, multiplicitás1), ...])
konst, faktorok = sp.factor_list(xn_minus_1)
print(f"x^{n_cik} - 1 faktorai GF(2) felett:")
for fakt, mult in faktorok:
    print(f"  ({fakt.as_expr()})^{mult}")

# Polinom kiértékelése adott pontban (mod p)
ertek = f.eval(1) % p
print("f(1) mod 2 =", ertek)


# ==============================================================================
# 3. MÁTRIXOK ÉS LINEÁRIS KÓDOK - GF(p) FELETT
# ==============================================================================
print("\n--- 3. MÁTRIXOK ÉS LINEÁRIS KÓDOK ---")

# Mátrix létrehozása (pl. egy (7,4) Hamming-kód generátormátrixa G = [I_4 | P])
G = Matrix([
    [1, 0, 0, 0, 1, 1, 0],
    [0, 1, 0, 0, 1, 0, 1],
    [0, 0, 1, 0, 0, 1, 1],
    [0, 0, 0, 1, 1, 1, 1]
])

# Alapműveletek
print("Mátrix mérete (sor, oszlop):", G.shape)
# Transzponálás: G.T
# Szeletelés (pl. P rész kinyerése: minden sor, 4. oszloptól a végéig)
P = G[:, 4:]
k, n = G.shape
I_nk = sp.eye(n - k)  # Egységmátrix létrehozása

# Paritásellenőrző mátrix összeállítása: H = [-P^T | I_{n-k}] mod p
# (GF(2)-ben -P^T == P^T, de általánosan a % p kezeli!)
H = (-P.T).row_join(I_nk).applyfunc(lambda val: val % 2)
print("H mátrix:\n", H)

# Ellenőrzés: G * H^T == 0 (mod 2)
ellenorzes = (G * H.T).applyfunc(lambda val: val % 2)
print("G * H^T mod 2 == 0?:", ellenorzes == sp.zeros(k, n - k))

# Kódolás: c = u * G (mod 2)
u_vec = Matrix([[1, 0, 1, 1]])  # 1x4 sorvektor
c_vec = (u_vec * G).applyfunc(lambda val: val % 2)
print("Üzenet:", list(u_vec), "-> Kódszó:", list(c_vec))

# Hibás vektor és Szindróma számítása: s = y * H^T (mod 2)
y_vec = Matrix([[1, 0, 1, 1, 1, 0, 0]])  # 1 bites hiba a 6. pozícióban (index 5)
szindroma = (y_vec * H.T).applyfunc(lambda val: val % 2)
print("Szindróma (s = y * H^T):", list(szindroma))


# ==============================================================================
# 4. KRITIKUS SYMPY TRÜKK: RREF, RANG, MAGTÉR ÉS INVERZ GF(p) FELETT!
# ==============================================================================
print("\n--- 4. LINEÁRIS ALGEBRA GF(p) FELETT (DomainMatrix) ---")
# FIGYELEM: A sima M.rref() racionális számok (Q) felett számol, ami TÖRTEKET ad!
# Véges test (GF(p)) feletti RREF-hez használd a DomainMatrix-ot!

M = Matrix([
    [1, 1, 0, 1, 1],
    [1, 0, 1, 1, 0],
    [0, 1, 1, 0, 1]
])

# Konvertálás GF(p) feletti DomainMatrix-szá (symmetric=False -> 0..p-1 értékek!)
p_test = 2
dm = DomainMatrix.from_Matrix(M).convert_to(GF(p_test, symmetric=False))

# 1. Redukált lépcsős alak (RREF) GF(p) felett -> pl. G szisztematikus alakra hozása
rref_dm, pivot_oszlopok = dm.rref()
rref_M = rref_dm.to_Matrix()
print("RREF GF(2) felett:\n", rref_M)
print("Pivot oszlopok:", pivot_oszlopok)

# 2. Magtér (Nullspace) GF(p) felett -> pl. H mátrix megkeresése tetszőleges G-ből!
# A nullspace() sorvektorokat ad vissza a DomainMatrix-ban, amikre M * v^T = 0
ns_dm = dm.nullspace()
H_auto = ns_dm.to_Matrix()
print("Magtér (H mátrix sorai) GF(2) felett:\n", H_auto)

# 3. Mátrix inverze és determinánsa mod p (négyzetes mátrixra)
A = Matrix([
    [1, 2],
    [3, 4]
])
p_mod = 5
print("det(A) mod 5:", A.det() % p_mod)
print("A^(-1) mod 5:\n", A.inv_mod(p_mod))


# ==============================================================================
# 5. GYORS SEGÉDFÜGGVÉNYEK HIBAJAVÍTÓ KÓDOLÁSHOZ
# ==============================================================================
print("\n--- 5. SEGÉDFÜGGVÉNYEK ---")

def hamming_suly(vektor):
    """Visszaadja egy vektor nem nulla elemeinek számát."""
    return sum(1 for elem in vektor if elem != 0)

def hamming_tavolsag(v1, v2):
    """Visszaadja két azonos hosszúságú vektor Hamming-távolságát."""
    return sum(1 for a, b in zip(v1, v2) if a != b)

v1 = [1, 0, 1, 1, 0]
v2 = [1, 1, 1, 0, 0]
print("v1 súlya:", hamming_suly(v1))
print("d(v1, v2):", hamming_tavolsag(v1, v2))