#Testing out semiring.py file 
#from semiring import BSemiring


#def main():
   # semiring = BSemiring(n=9, i=5)
   # print(semiring, end="\n\n")
   # semiring.cayley_add()
   # print()
   # semiring.cayley_mult()


#if __name__ == "__main__":
   # main() 

#testing matrix_semiring
'''
from semiring import BSemiring
from matrix_semiring import SemiringMatrix

s = BSemiring(9, 5)

A = SemiringMatrix(s, [
    [1, 2],
    [3, 4]
])

B = SemiringMatrix(s, [
    [2, 1],
    [0, 1]
])

print("A + B:")
print(A + B)

print("\nA @ B:")
print(A @ B)
'''
'''
from semiring import BSemiring
from matrix_semiring import SemiringMatrix

s = BSemiring(9, 5)

M = SemiringMatrix(s, [
    [1, 2],
    [3, 4]
])

print("M:")
print(M)

print("\n3M:")
print(M.scalar_mult(3))

print("\nM^2:")
print(M ** 2)

print("\np(M) where p(t) = 2 + 3t + t^2:")
print(M.eval_polynomial([2, 3, 1]))
'''

#test key_exchange

from semiring import BSemiring
from matrix_semiring import SemiringMatrix
from key_exchange import key_exchange
from encryption import encrypt_message


def main():
    s = BSemiring(9, 5)

    M = SemiringMatrix(s, [
        [1, 8, 7],
        [6, 0, 5],
        [3, 2, 1]
    ])

    M1 = SemiringMatrix(s, [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8]
    ])

    M2 = SemiringMatrix(s, [
        [1, 0, 2],
        [0, 1, 3],
        [4, 0, 1]
    ])

    # Example private polynomials
    # 3t  -> [0, 3]
    # t   -> [0, 1]
    # t^2 -> [0, 0, 1]
    alice_left_poly = [0, 3]
    alice_right_poly = [0, 1]

    bob_left_poly = [0, 1]
    bob_right_poly = [0, 0, 1]

    result = key_exchange(
        M, M1, M2,
        alice_left_poly, alice_right_poly,
        bob_left_poly, bob_right_poly
    )

    print("Alice public:")
    print(result["alice_public"])
    print()

    print("Bob public:")
    print(result["bob_public"])
    print()

    print("Alice shared:")
    print(result["alice_shared"])
    print()

    print("Bob shared:")
    print(result["bob_shared"])
    print()

    print("Shared keys match:", result["match"])

    # 🔐 Encryption demo
    print("\n--- Encryption Demo ---\n")

    message = "HELLO"
    encrypted = encrypt_message(result["alice_shared"], message)

    print("Message:", message)
    print("Message numbers:", encrypted["message_numbers"])
    print("Padded numbers:", encrypted["padded_numbers"])
    print("Blocks:", encrypted["blocks"])
    print("Encrypted blocks:", encrypted["encrypted_blocks"])


if __name__ == "__main__":
    main()