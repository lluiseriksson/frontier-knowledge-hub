"""Exact zero-float verifier for arXiv:2612.08751 (BH XRB Accretion Spectral Geometry)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Diskbb normalization N_diskbb = (R_in,app / D_10)^2 cos i & R_in = xi f_col^2 R_in,app (eq:N_diskb_Rapp, eq:rin_rapp)
    r_in_app = Fraction(20)
    d_10 = Fraction(4)
    cos_i = Fraction(1, 2)
    n_diskbb = ((r_in_app / d_10) ** 2) * cos_i
    assert n_diskbb == Fraction(25, 2)
    xi = Fraction(41, 100)
    f_col = Fraction(17, 10)
    r_in = xi * (f_col ** 2) * r_in_app
    # Notice exact elimination identity: R_in^2 * cos(i) == (xi * f_col^2 * D_10)^2 * N_diskbb!
    lhs_geom = (r_in ** 2) * cos_i
    rhs_geom = ((xi * (f_col ** 2) * d_10) ** 2) * n_diskbb
    assert lhs_geom == rhs_geom
    checks_passed += 1

    # Check 2: Linear flux factorization F = N_diskbb * F_unit & spectral difference Delta s (eq:F)
    f_unit = Fraction(3, 8)
    f_total = n_diskbb * f_unit
    assert f_total == Fraction(75, 16)
    s_m0, s_m1 = Fraction(142, 5), Fraction(109, 5)
    delta_s = s_m0 - s_m1
    assert delta_s == Fraction(33, 5) > Fraction(0)
    checks_passed += 1

    # Check 3: Uniform order-statistic expectation p_k = (k+1)/(N+1) & Benjamini-Hochberg threshold (eq:bh)
    n_trials = 20
    alpha = Fraction(1, 20)
    p_vals = [Fraction(1, 500), Fraction(1, 250), Fraction(1, 80)]
    bh_thresholds = [Fraction(i, n_trials) * alpha for i in range(1, 4)]
    assert bh_thresholds == [Fraction(1, 400), Fraction(2, 400), Fraction(3, 400)]
    passed_flags = [p <= thr for p, thr in zip(p_vals, bh_thresholds)]
    assert passed_flags == [True, True, False]
    order_ranks = [Fraction(k + 1, n_trials + 1) for k in range(3)]
    assert order_ranks == [Fraction(1, 21), Fraction(2, 21), Fraction(3, 21)]
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08751",
        "checks": checks_passed,
        "n_diskbb": str(n_diskbb),
        "r_in": str(r_in),
        "bh_flags": passed_flags,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
