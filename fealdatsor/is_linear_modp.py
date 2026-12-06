def is_linear_code_mod_p(code_words: list[str], p: int) -> bool:
    words = set(code_words)
    for u in code_words:
        for v in code_words:
            s=""
            for a,b in zip(u,v):
                s += str((int(a) + int(b)) % p)
            if s not in words:
                return False 
    return True

assert is_linear_code_mod_p(['00', '11', '22'], 3) == True, "is_linear_code_mod_p(['00', '11', '22'], 3) eredménye hibás"
assert is_linear_code_mod_p(['00', '11'], 3) == False, "is_linear_code_mod_p(['00', '11'], 3) eredménye hibás"
assert is_linear_code_mod_p(['000', '110', '011', '101'], 2) == True, 'a bináris eset p = 2'
assert is_linear_code_mod_p(['00', '12', '24', '31', '43'], 5) == True, "is_linear_code_mod_p(['00', '12', '24', '31', '43'], 5) eredménye hibás"
assert is_linear_code_mod_p(['00', '12', '24'], 5) == False, "is_linear_code_mod_p(['00', '12', '24'], 5) eredménye hibás"
print("OK!")