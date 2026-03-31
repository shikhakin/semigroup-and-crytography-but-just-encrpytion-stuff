from matrix_semiring import SemiringMatrix


ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def char_to_num(c):
    return ALPHABET.index(c.upper())


def num_to_char(n):
    return ALPHABET[n % 26]


def text_to_numbers(text):
    text = text.replace(" ", "").upper()
    return [char_to_num(c) for c in text if c in ALPHABET]


def pad_numbers(numbers, block_size):
    padded = numbers[:]
    while len(padded) % block_size != 0:
        padded.append(0)  # pad with A = 0
    return padded


def numbers_to_blocks(numbers, block_size):
    return [
        numbers[i:i + block_size]
        for i in range(0, len(numbers), block_size)
    ]


def encrypt_block(shared_key, block):
    semiring = shared_key.semiring
    vector = SemiringMatrix(semiring, [[x] for x in block])
    encrypted = shared_key @ vector
    return encrypted.data.flatten().tolist()


def encrypt_message(shared_key, message):
    block_size = shared_key.data.shape[0]
    numbers = text_to_numbers(message)
    padded = pad_numbers(numbers, block_size)
    blocks = numbers_to_blocks(padded, block_size)

    encrypted_blocks = [encrypt_block(shared_key, block) for block in blocks]
    return {
        "message_numbers": numbers,
        "padded_numbers": padded,
        "blocks": blocks,
        "encrypted_blocks": encrypted_blocks
    }