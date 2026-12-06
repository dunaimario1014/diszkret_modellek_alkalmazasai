from itertools import combinations, product
from random import randint, sample

from sympy import Matrix, eye, ones


def _binary_matrix(matrix):
    return matrix.applyfunc(lambda value: int(value) % 2)


def _binary_vectors(length):
    return (Matrix(bits) for bits in product((0, 1), repeat=length))


class LinearEncoder:
    def __init__(self, P):
        self.P = _binary_matrix(P)
        self.G = _binary_matrix(eye(self.P.rows).row_join(self.P))
        self.H = _binary_matrix((-self.P.T).row_join(eye(self.P.cols)))

        k = self.P.rows
        n = self.G.cols
        m = self.H.rows

        # A kód minimális Hamming-távolságának (d) meghatározása
        if k == 0 or n == 0:
            d = 0
        elif k <= 20:
            row_masks = [
                sum(int(self.G[r, c]) << c for c in range(n))
                for r in range(k)
            ]
            d = n + 1
            cw_mask = 0
            for i in range(1, 1 << k):
                bit = (i & -i).bit_length() - 1
                cw_mask ^= row_masks[bit]
                w = bin(cw_mask).count('1')
                if w < d:
                    d = w
                    if d == 1:
                        break
        else:
            col_masks = [
                sum(int(self.H[r, c]) << r for r in range(m))
                for c in range(n)
            ]
            d = n + 1
            for w in range(1, n + 1):
                found = False
                for positions in combinations(range(n), w):
                    syn = 0
                    for pos in positions:
                        syn ^= col_masks[pos]
                    if syn == 0:
                        d = w
                        found = True
                        break
                if found:
                    break

        # A kód garantált hibajavító képessége: t = floor((d - 1) / 2)
        t = (d - 1) // 2 if d >= 1 else 0

        col_masks = [
            sum(int(self.H[r, c]) << r for r in range(m))
            for c in range(n)
        ]

        # Csak a legfeljebb t súlyú hibavektorok javíthatók garantáltan
        self._syndrome_to_error = {0: 0}
        for weight in range(1, t + 1):
            for positions in combinations(range(n), weight):
                syn_mask = 0
                err_mask = 0
                for pos in positions:
                    syn_mask ^= col_masks[pos]
                    err_mask |= 1 << pos
                self._syndrome_to_error[syn_mask] = err_mask

    def encode(self, message_vector):
        msg = _binary_matrix(Matrix(message_vector))
        return _binary_matrix(self.G.T * msg)

    def decode(self, encoded_message):
        received = _binary_matrix(Matrix(encoded_message))
        if received.rows != self.H.cols or received.cols != 1:
            return None

        syndrome = _binary_matrix(self.H * received)
        syn_mask = sum(int(syndrome[r, 0]) << r for r in range(syndrome.rows))

        err_mask = self._syndrome_to_error.get(syn_mask)
        if err_mask is None:
            return None

        error_vector = Matrix([(err_mask >> j) & 1 for j in range(self.G.cols)])
        corrected = _binary_matrix(received + error_vector)
        return Matrix(corrected[:self.P.rows, 0])


if __name__ == '__main__':
    rows = 3
    cols = 4
    assert rows <= 2 ** cols - 1 - cols
    for _ in range(10):
        # legalább 1 hibát javító
        P = Matrix(sample([list(v) for v in product((0, 1), repeat=cols) if sum(v) > 2], rows))
        try:
            encoder = LinearEncoder(P)
        except NotImplementedError:
            print('Constructor not implemented yet!')
            exit(1)
        for _ in range(100):
            original_message = Matrix([randint(0, 1) for _ in range(rows)])
            try:
                encoded_message = encoder.encode(original_message)
                decoded_message = encoder.decode(encoded_message)
                assert decoded_message == original_message, f'{decoded_message=} {original_message=}'
                error_idx = randint(0, rows + cols - 1)
                encoded_message[error_idx, 0] = 1 - encoded_message[error_idx, 0]
                wrong_code_decoded_message = encoder.decode(encoded_message)
                assert wrong_code_decoded_message == original_message, f'{wrong_code_decoded_message=} {original_message=}'
            except NotImplementedError:
                print('Encode and or Decode not implemented yet!')
                continue
    print('OK!')


# Teszteléshez használt függvények
def encode_with_P(P, message_vector):
    return LinearEncoder(P).encode(message_vector)


def decode_with_P(P, encoded_message):
    return LinearEncoder(P).decode(encoded_message)