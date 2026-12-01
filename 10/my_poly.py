class my_poly:
    def __init__(self, F: list[int]):
        coeffs = list(F)
        while self.coeffs[-1] == 0:
            self.coeffs.pop()

    def deg(self) -> int:
        return len(self.coeffs) - 1


    def __eq__(self, other) -> bool:

        if self.deg() != other.deg():
            return False

        for a,b in zip(self.coeffs, other.coeffs):
            if a != b:
                return False
        return True
            
    def __add__(self, other):
        n = max(len(self.coeffs), len(other.coeffs))
        res = [0] * n
        for i,c in enumerate(self.coeffs):
            res[i] += c
        for i,c in enumerate(other.coeffs):
            res[i] += c
        return my_poly(res)


    def __mul__(self, other):
        n = max(len(self.coeffs), len(other.coeffs))
        res = [0] * n
        for i,a in enumerate(self.coeffs):
            for j,b in enumerate(other.coeffs):
                res[i+j] += a*b
        return my_poly(res)


    def __repr__(self) -> str:
        return f"my_poly({self.coeffs})"

f = my_poly([2, 3, 4])
g = my_poly([5, 1])
assert f.deg() == 2, 'my_poly([2, 3, 4]).deg() eredménye hibás'
assert my_poly([5, 1, 0, 0]).deg() == 1, 'my_poly([5, 1, 0, 0]).deg() eredménye hibás'
assert my_poly([5, 1, 0, 0]) == g, 'my_poly([5, 1, 0, 0]) és my_poly([5, 1]) ugyanaz a polinom'
assert not (f == g), 'my_poly([2, 3, 4]) és my_poly([5, 1]) nem ugyanaz a polinom'
assert f + g == my_poly([7, 4, 4]), 'my_poly([2, 3, 4]) + my_poly([5, 1]) eredménye hibás'
assert my_poly([1, 2]) + my_poly([1, -2]) == my_poly([2]), 'my_poly([1, 2]) + my_poly([1, -2]) eredménye hibás'
assert my_poly([2, 3]) * g == my_poly([10, 17, 3]), 'my_poly([2, 3]) * my_poly([5, 1]) eredménye hibás'
assert f * g == my_poly([10, 17, 23, 4]), 'my_poly([2, 3, 4]) * my_poly([5, 1]) eredménye hibás'
assert f * my_poly([0]) == my_poly([0]), 'my_poly([2, 3, 4]) * my_poly([0]) eredménye hibás'
print('OK!')