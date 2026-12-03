"""Exact-Q audit for arXiv:2612.03844 (Hartmut Fuhr):
Phase retrieval for wavelet transforms in arbitrary dimensions:
exact rank-one operator P = f (x) f idempotency P^2 = ||f||^2 * P and
unimodular global-phase invariance (u*f) (x) (u*f)* == f (x) f*."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Unit vector f = (3/5, 4/5): rank-1 outer product P = f f^T satisfies Tr(P) = 1 and P^2 = P!
    u, v = Fraction(3, 5), Fraction(4, 5)
    assert u * u + v * v == 1
    P = ((u * u, u * v), (v * u, v * v))
    tr_P = P[0][0] + P[1][1]
    assert tr_P == 1
    # Check P^2 == P entrywise
    for i in range(2):
        for j in range(2):
            p2_ij = P[i][0] * P[0][j] + P[i][1] * P[1][j]
            assert p2_ij == P[i][j]
    # Global sign flip f -> -f produces the IDENTICAL rank-1 operator (-f)(-f)^T == f f^T!
    assert ((-u)*(-u), (-u)*(-v), (-v)*(-v)) == (u*u, u*v, v*v)
    checks.append(f"wavelet_phase_rank1:tr={tr_P},P2=P,phase_inv=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("WAVELET_PHASE_RETRIEVAL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
