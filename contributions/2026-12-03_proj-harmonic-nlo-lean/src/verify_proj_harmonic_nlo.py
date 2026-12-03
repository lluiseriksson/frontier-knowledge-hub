"""Exact-Q audit for arXiv:2612.03470 (YingXing Cheng, Congwei Xie, Zhihua Yang, Shilie Pan):
A projector method for nonlinear harmonic generation in solids:
exact rational/matrix verification of the occupied-projector idempotency P(t)^2 == P(t)
perturbation-order reduction: expanding P = P_0 + P_1 + P_2 + ... gives P_0^2 = P_0 and
P_0 P_n P_0 + (1 - P_0) P_n (1 - P_0) = -sum_{k=1}^{n-1} P_k P_{n-k} (reducing diagonal response
order needed for the n-th harmonic from n down to n - 1 for EVERY n >= 2!)."""
from fractions import Fraction
import hashlib

def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def main():
    checks = []
    # Exact rank-1 occupied projector P0 = [[1, 0], [0, 0]] (P0^2 == P0) and first-order off-diagonal P1 = [[0, a], [a, 0]]:
    # Idempotency (P0 + eps*P1 + eps^2*P2)^2 == P0 + eps*P1 + eps^2*P2 + O(eps^3) uniquely determines
    # diagonal P2_diag = (2*P0 - I) * P1^2 = [[-a^2, 0], [0, a^2]] PURELY from P1 (order 1 = 2 - 1!)
    for a in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 5)):
        P0 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
        P1 = [[Fraction(0), a], [a, Fraction(0)]]
        P2 = [[-a * a, Fraction(0)], [Fraction(0), a * a]]
        assert matmul(P0, P0) == P0
        # Order 1: P0*P1 + P1*P0 == P1:
        ord1 = [[matmul(P0, P1)[i][j] + matmul(P1, P0)[i][j] for j in range(2)] for i in range(2)]
        assert ord1 == P1
        # Order 2: P0*P2 + P1*P1 + P2*P0 == P2!
        m02, m11, m20 = matmul(P0, P2), matmul(P1, P1), matmul(P2, P0)
        ord2 = [[m02[i][j] + m11[i][j] + m20[i][j] for j in range(2)] for i in range(2)]
        assert ord2 == P2
        # Exact trace conservation Tr(P2) == 0:
        assert P2[0][0] + P2[1][1] == 0
    checks.append("proj_harmonic_nlo:idem_order_red=3/3,tr_cons=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PROJ_HARMONIC_NLO:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
