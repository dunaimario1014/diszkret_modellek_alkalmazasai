class RepCode:
    def __init__(self, k: int):
        self.k = k
    def encode(self, msg: str):
        ret = ""
        for k in msg:
            ret += self.k*k
        return ret
                    
    def decode(self, coded_msg: str): # only notify about errors
        #111000111
        if len(coded_msg) % self.k != 0:
            return None
        ret = ""
        for i in range(0,len(coded_msg), self.k):
            block = coded_msg[i:i+self.k]
            if block != block[0] * self.k:
                return None
            else:
                ret += block[0]
        return ret
        
    def decode_with_correction(self, coded_msg: str): # if there are errors, try to correct them
        pass

rc = RepCode(3)
assert rc.encode('101') == '111000111', 'encode(101) eredménye hibás'
assert rc.decode('111000111') == '101', 'hibátlan kódszó dekódolása hibás'
assert rc.decode('111010111') is None, 'a hibát nem jelezte a decode'
assert rc.decode_with_correction('111010111') == '101', 'egy hiba javítása nem sikerült'
assert RepCode(5).decode_with_correction('1101000010') == '10', 'blokkonként két hiba javítása nem sikerült'
print("OK!")