def is_linear_code(code_words: list[str]) -> bool:
    words = set(code_words)
    for u in code_words:
        for v in code_words:
            s=""
            for a,b in zip(u,v):
                s += str(int(a)^int(b))
            if s not in words:
                return False 
    return True

assert is_linear_code(['000', '110', '011', '101']) == True, "is_linear_code(['000', '110', '011', '101']) eredménye hibás"
assert is_linear_code(['000', '100', '010']) == False, "is_linear_code(['000', '100', '010']) eredménye hibás"
assert is_linear_code(['0000', '0011', '0101', '0110', '1001', '1010', '1100', '1111']) == True, 'a párosra kiegészítés kódja lineáris'
assert is_linear_code(['001', '010', '100', '111']) == False, 'a páratlanra kiegészítés kódja nem lineáris'
assert is_linear_code(['0000', '1111']) == True, "is_linear_code(['0000', '1111']) eredménye hibás"
print("OK!")