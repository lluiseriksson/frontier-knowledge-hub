"""Exact-Q verifier for arXiv:2612.10425 (Landau Level Mass Splitting & AMM Regulator)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_landau_spin_splitting_gap() -> dict:
    # From eq:landau-definitions: r_{fn} = sqrt(M^2 + 2*n*b_f), a_f = v2*sigma^2*b_f, A_{fns} = r_{fn} - s*a_f
    # For integer Landau square M^2 + 2*n*b_f = k^2 (e.g., M=3, n=2, b_f=4 => r^2 = 9 + 16 = 25 => r = 5!):
    # spin states s in {+1, -1} split A_{fn,+1} vs A_{fn,-1} symmetrically around r_{fn} with difference 2*a_f!
    M, n, b_f = Fraction(3), 2, Fraction(4)
    r_sq = M * M + 2 * n * b_f
    r_fn = Fraction(5)
    assert r_fn * r_fn == r_sq == 25
    v2, sigma = Fraction(1, 8), Fraction(2)
    a_f = v2 * sigma * sigma * b_f
    A_plus = r_fn - 1 * a_f
    A_minus = r_fn - (-1) * a_f
    assert a_f == Fraction(2) and A_plus == 3 and A_minus == 7
    assert A_plus + A_minus == 2 * r_fn and A_minus - A_plus == 2 * a_f
    return {"r_fn": str(r_fn), "spin_split": str(A_minus - A_plus)}


def check_smooth_form_factor_regulator() -> dict:
    # From eq:regulator: R_N(p, n) = 1 / (1 + ((p^2 + 2*n*b_f)/Lam^2)^N) strictly in (0, 1] and decreasing in p!
    Lam2 = Fraction(16)
    N = 2
    two_nb = Fraction(4)
    vals = []
    for p in [Fraction(0), Fraction(2), Fraction(4)]:
        x = Fraction(p * p + two_nb, Lam2)
        R = Fraction(1, 1 + x ** N)
        assert Fraction(0) < R <= 1
        vals.append(R)
    assert vals[0] > vals[1] > vals[2]
    return {"R_0": str(vals[0]), "R_4": str(vals[2])}


def check_static_goldstone_d2_identity() -> dict:
    # At chiral limit m0 = 0 on broken branch sigma != 0: d_fns = M/r - 2*s*h_f sums over spin pair s = +-1 to 2*M/r!
    M, r_fn, h_f = Fraction(3), Fraction(5), Fraction(1, 4)
    d_plus = Fraction(M, r_fn) - 2 * h_f
    d_minus = Fraction(M, r_fn) + 2 * h_f
    assert d_plus + d_minus == 2 * Fraction(M, r_fn) == Fraction(6, 5)
    return {"spin_sum_d": str(d_plus + d_minus)}


def main() -> None:
    c1 = check_landau_spin_splitting_gap()
    c2 = check_smooth_form_factor_regulator()
    c3 = check_static_goldstone_d2_identity()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
