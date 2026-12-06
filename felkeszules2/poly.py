class my_poly:
    def __init__(self, F:list[int]):
        #listává alakítjuk
        self.F = list(F)
        while self.F and self.F[-1] == 0:
            self.F.pop()
    def deg(self) -> int:
        #fokszám -> a lista hossza-1 a konstans miatt
        return len(self.F)-1
    def __eq__(self, other) -> bool:
        #két polinom akkor egyenlő, ha minden tagja egyenlő
        return self.F == other
    def __add__(self, other):
        #Az összeadás együtthatóként történik
        ret = []
        for i in range(max(len(self.F),len(other.F))):
            a = self.F[i] if i < len(self.F) else 0
            b = other.F[i] if i < len(other.F) else 0
            ret.append(a+b)
        return my_poly(ret)
        
    def __mul__(self, other):
        ret = [0] * (len(self.F)+len(other.F)-1)
        for i in range(len(self.F)):
            for j in range(len(other.F)):
                ret[i+j] += self.F[i]*other.F[j]
        return my_poly(ret)
    def __repr__(self) -> str:
        pass

    def eval(self, r:int) -> int:
        res = 0
        for c in reversed(self.F):
            res = res * r + c
        return res

f = my_poly([2, 3, 4])
assert f.eval(0) == 2, 'my_poly([2, 3, 4]).eval(0) eredménye hibás'
assert f.eval(2) == 24, 'my_poly([2, 3, 4]).eval(2) eredménye hibás'
assert f.eval(-1) == 3, 'my_poly([2, 3, 4]).eval(-1) eredménye hibás'
assert my_poly([1, 0, 0, 1]).eval(3) == 28, 'my_poly([1, 0, 0, 1]).eval(3) eredménye hibás'
assert my_poly([5]).eval(10) == 5, 'my_poly([5]).eval(10) eredménye hibás'
print('OK!')