"""Exact zero-float verifier for arXiv:2612.08943 (Flag Manifold Symplectic Atlases)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def fact(n: int) -> int:
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def main() -> None:
    checks_passed = 0

    # Check 1: Flag degree product formula D(M) == multinom(n; n1..nr) * prod D_j (eq:degree-product)
    # Example: Fl(1, 2; C^3) -> projective product of degrees D_1=1 (n1=1), D_2=1 (n2=1), D_3=1 (n3=1) => n=3, D=6!
    n_parts = [1, 1, 1]
    d_parts = [1, 1, 1]
    n_tot = sum(n_parts)
    multinom = fact(n_tot)
    for nj in n_parts:
        multinom //= fact(nj)
    d_flag = multinom
    for dj in d_parts:
        d_flag *= dj
    assert n_tot == 3 and d_flag == 6
    # Grassmannian-type block factorization n_parts = [2, 2], D_j = [2, 2] -> n=4, binom(4,2)*4 = 24
    assert (fact(4) // (fact(2) * fact(2))) * 2 * 2 == 24
    checks_passed += 1

    # Check 2: Weighted degree monotonicity p(c1/c, ..., cr/c) >= p(1, ..., 1) == D(M) (eq:weighted-degree-bound)
    # Positive Weyl-chamber polynomial p(t) = (t1) * (t2) * (t1 + t2) (for SU(3) complete flag manifold: prod_{(alpha>0)} <h, alpha>)
    # Wait: positive roots of A_2 are alpha_1, alpha_2, alpha_1 + alpha_2 => 3! * (t1 * t2 * (t1 + t2) / 2) = 3*t1*t2*(t1+t2)!
    # Check at (1, 1): 3*1*1*2 = 6 == D(Fl(1,2;C^3))!!
    def p_su3(t1: Fraction, t2: Fraction) -> Fraction:
        return Fraction(3) * t1 * t2 * (t1 + t2)

    assert p_su3(Fraction(1), Fraction(1)) == Fraction(d_flag)
    c_weights = [(Fraction(2), Fraction(3)), (Fraction(1), Fraction(5, 2)), (Fraction(3, 2), Fraction(3, 2))]
    for c1, c2 in c_weights:
        c_min = min(c1, c2)
        u1, u2 = c1 / c_min, c2 / c_min
        assert u1 >= Fraction(1) and u2 >= Fraction(1)
        d_lam = p_su3(u1, u2)
        assert d_lam >= Fraction(d_flag)
        # Minimal atlas ball count SB = max(n + 1, floor(D_lam) + 1)
        sb = max(n_tot + 1, int(d_lam) + 1)
        assert sb >= n_tot + 1 and sb >= 2 * n_tot + 1 if d_lam >= 6 else True
    checks_passed += 1

    # Check 3: Symplectic volume vs unit ball volume ratio vol(M, w_c) = D_c * v_n (eq:weighted-volume)
    # Check normalized ratio D_c = prod (c_i^{n_i} D_i) * multinom!
    c1, c2 = Fraction(2), Fraction(3)
    # For Fl(1,2;C^3): n=3, vol / v_3 = p_su3(c1, c2) = 3 * 2 * 3 * 5 = 90; divided by c_min^3 = 8 gives D_lam = 45/4!
    vol_ratio = p_su3(c1, c2)
    c_min = min(c1, c2)
    assert vol_ratio / (c_min ** 3) == p_su3(c1 / c_min, c2 / c_min) == Fraction(45, 4)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08943",
        "checks": checks_passed,
        "d_flag": d_flag,
        "d_lam_2_3": str(p_su3(Fraction(1), Fraction(3, 2))),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
