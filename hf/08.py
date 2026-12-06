from random import randint

from sympy import Matrix, eye, ones


def _binary_matrix(matrix):
    return matrix.applyfunc(lambda value: int(value) % 2)


class LinearEncoder:
    def __init__(self, P):
        self.P = _binary_matrix(P)
        self.G = _binary_matrix(eye(self.P.rows).row_join(self.P))
        self.H = _binary_matrix((-self.P.T).row_join(eye(self.P.cols)))

    def encode(self, message_vector):
        msg = _binary_matrix(message_vector)
        return _binary_matrix(self.G.T * msg)

    def decode(self, encoded_message):
        received = _binary_matrix(encoded_message)
        syndrome = _binary_matrix(self.H * received)
        if any(syndrome):
            return None
        return received[:self.P.rows, :]


if __name__ == '__main__':
    rows = 10
    cols = 10
    for _ in range(10):
        P = Matrix(rows, cols, lambda _r, _c: randint(0, 1))
        for r in range(rows):
            P[r, randint(0, cols - 1)] = 1
        for c in range(cols):
            P[randint(0, rows - 1), c] = 1
        try:
            encoder = LinearEncoder(P)
        except NotImplementedError:
            print('Constructor not implemented yet!')
            exit(1)
        for _ in range(100):
            original_message = Matrix(rows, 1, lambda _r, _c: randint(0, 1))
            try:
                encoded_message = encoder.encode(original_message)
                decoded_message = encoder.decode(encoded_message)
                assert decoded_message == original_message, f'{decoded_message=} {original_message=}'
                error_idx = randint(0, rows + cols - 1)
                encoded_message[error_idx, 0] = 1 - encoded_message[error_idx, 0]
                wrong_code_decoded_message = encoder.decode(encoded_message)
                assert wrong_code_decoded_message == None, f'{wrong_code_decoded_message=}'
            except NotImplementedError:
                print('Encode and or Decode not implemented yet!')
                exit(1)
    print('OK')


# Teszteléshez használt függvények
def encode_with_P(P, message_vector):
    return LinearEncoder(P).encode(message_vector)


def decode_with_P(P, encoded_message):
    return LinearEncoder(P).decode(encoded_message)