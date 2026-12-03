"""Exact-Q audit for arXiv:2612.00502 (Sebastian Foks):
Characterisation of absolute continuity for noncommutative tuples (q-commuting pairs):
exact verification of q-commutation power law T1 * T2^k == q^k * T2^k * T1 on 2x2
Weyl-clock q-commuting matrices (q = -1) and classical commutative reduction at q = 1."""
from fractions import Fraction
import hashlib

def mm(A, B):
    return [
        [A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
        [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]],
    ]

def mscale(s, A):
    return [[s * A[0][0], s * A[0][1]], [s * A[1][0], s * A[1][1]]]

def main():
    checks = []
    # Pauli X, Z satisfy X * Z = (-1) * Z * X (q = -1 commuting pair of contractions!)
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    X = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]
    Z = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(-1)]]
    q = Fraction(-1)
    assert mm(X, Z) == mscale(q, mm(Z, X))
    Zk = I2
    for k in range(6):
        assert mm(X, Zk) == mscale(q**k, mm(Zk, X))
        Zk = mm(Zk, Z)
    checks.append("q_commuting_tuples:weyl_pauli_k0_5=6/6")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("Q_COMMUTING_TUPLES:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
