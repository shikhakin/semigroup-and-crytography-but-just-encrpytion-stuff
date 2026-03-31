from matrix_semiring import SemiringMatrix


def compute_public_key(M, M1, M2, left_poly, right_poly):
    left_matrix = M1.eval_polynomial(left_poly)
    right_matrix = M2.eval_polynomial(right_poly)
    return left_matrix @ M @ right_matrix


def compute_shared_key(other_public, M1, M2, left_poly, right_poly):
    left_matrix = M1.eval_polynomial(left_poly)
    right_matrix = M2.eval_polynomial(right_poly)
    return left_matrix @ other_public @ right_matrix


def key_exchange(M, M1, M2, alice_left_poly, alice_right_poly, bob_left_poly, bob_right_poly):
    alice_public = compute_public_key(M, M1, M2, alice_left_poly, alice_right_poly)
    bob_public = compute_public_key(M, M1, M2, bob_left_poly, bob_right_poly)

    alice_shared = compute_shared_key(bob_public, M1, M2, alice_left_poly, alice_right_poly)
    bob_shared = compute_shared_key(alice_public, M1, M2, bob_left_poly, bob_right_poly)

    return {
        "alice_public": alice_public,
        "bob_public": bob_public,
        "alice_shared": alice_shared,
        "bob_shared": bob_shared,
        "match": (alice_shared.data == bob_shared.data).all()
    }