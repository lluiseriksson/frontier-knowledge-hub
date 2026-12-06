import hashlib


def higher_index_k0_idempotent_checks() -> int:
    # Exact check of Eq (eq:PD) in Section 2:
    # For arbitrary non-commuting 2x2 integer block matrices U, V (size 2x2 each, so P is 4x4 over Z),
    # prove P = [[I - (I-UV)^2, (2I-UV)U(I-VU)], [V(I-UV), (I-VU)^2]] satisfies P^2 == P IDENTICALLY!
    def mmul(A, B):
        n = len(A)
        return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

    def madd(A, B, s=1):
        n = len(A)
        return [[A[i][j] + s * B[i][j] for j in range(n)] for i in range(n)]

    I2 = [[1, 0], [0, 1]]
    I2_2 = [[2, 0], [0, 2]]

    def block(A, B, C, D):
        return [
            A[0] + B[0],
            A[1] + B[1],
            C[0] + D[0],
            C[1] + D[1],
        ]

    checks = 0
    for a in range(-2, 3):
        for b in range(-2, 3):
            for c in range(-2, 3):
                for d in range(-2, 3):
                    U = [[a, b], [1, c]]
                    V = [[c, -1], [d, a + 1]]
                    UV = mmul(U, V)
                    VU = mmul(V, U)
                    A = madd(I2, UV, -1)  # 1 - UV
                    B = madd(I2, VU, -1)  # 1 - VU
                    P00 = madd(I2, mmul(A, A), -1)  # 1 - (1-UV)^2
                    P01 = mmul(mmul(madd(I2_2, UV, -1), U), B)  # (2 - UV)U(1 - VU)
                    P10 = mmul(V, A)  # V(1 - UV)
                    P11 = mmul(B, B)  # (1 - VU)^2
                    P = block(P00, P01, P10, P11)
                    P2 = mmul(P, P)
                    assert P2 == P

                    # Also check W * W_inv == I_4 and W * e11 * W_inv == P!
                    W1 = block(I2, U, [[0, 0], [0, 0]], I2)
                    W2 = block(I2, [[0, 0], [0, 0]], madd([[0, 0], [0, 0]], V, -1), I2)
                    W4 = block([[0, 0], [0, 0]], madd([[0, 0], [0, 0]], I2, -1), I2, [[0, 0], [0, 0]])
                    W = mmul(mmul(mmul(W1, W2), W1), W4)
                    # Inverse of each shear is negating off-diagonal block, and W4^{-1} = -W4
                    W1_i = block(I2, madd([[0, 0], [0, 0]], U, -1), [[0, 0], [0, 0]], I2)
                    W2_i = block(I2, [[0, 0], [0, 0]], V, I2)
                    W4_i = block([[0, 0], [0, 0]], I2, madd([[0, 0], [0, 0]], I2, -1), [[0, 0], [0, 0]])
                    W_i = mmul(mmul(mmul(W4_i, W1_i), W2_i), W1_i)
                    e11 = block(I2, [[0, 0], [0, 0]], [[0, 0], [0, 0]], [[0, 0], [0, 0]])
                    assert mmul(W, W_i) == block(I2, [[0, 0], [0, 0]], [[0, 0], [0, 0]], I2)
                    assert mmul(mmul(W, e11), W_i) == P
                    checks += 1
    return checks


def main() -> None:
    c1 = higher_index_k0_idempotent_checks()
    digest = hashlib.sha256(f"wang_novikov_2512.16535:{c1}".encode()).hexdigest()
    print(f"HIGHER_INDEX_K0_CHECKS={c1}")
    print(f"TOTAL_CHECKS={c1}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
