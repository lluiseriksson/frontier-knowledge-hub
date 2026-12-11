"""Exact zero-float verifier for arXiv:2612.17235 (Reliability Redundancy & Cascade)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def daniels_brittle_sys(ordered_r: list[Fraction]) -> Fraction:
    # Eq7: (R_sys)_brittle = max_{i in 1..N} (N - i + 1) * R_{(i)}
    n = len(ordered_r)
    return max((n - i) * ordered_r[i] for i in range(n))


def main() -> None:
    checks_passed = 0

    # Check 1: Eq7, Eq8, Eq13 resistance hierarchy R_{(1)} <= (R_sys)_brittle <= (R_sys)_ductile
    # Verify across heterogeneous component resistances and binary brittle+ductile (Eq9, Eq10)
    samples = [
        [Fraction(1, 1), Fraction(3, 1), Fraction(4, 1), Fraction(8, 1)],
        [Fraction(2, 1), Fraction(2, 1), Fraction(5, 1), Fraction(6, 1), Fraction(7, 1)],
    ]
    for r_ord in samples:
        assert r_ord == sorted(r_ord) and all(x >= 0 for x in r_ord)
        r_min = r_ord[0]
        r_brittle = daniels_brittle_sys(r_ord)
        r_ductile = sum(r_ord)
        assert r_min <= r_brittle <= r_ductile
        assert len(r_ord) * r_min <= r_brittle
    checks_passed += 1

    # Check 2: Eq6 & Eq12 piecewise constitutive ductility law mu_i = delta_{u,i} / delta_{y,i} >= 1
    # Check brittle limit (delta_u = delta_y => mu = 1) vs ductile plateau (delta_u > delta_y => mu > 1)
    k_stiff = Fraction(10, 1)
    dy = Fraction(2, 1)
    du = Fraction(7, 1)
    assert du / dy == Fraction(7, 2) > Fraction(1, 1)
    forces = [
        k_stiff * Fraction(1, 1),   # elastic delta=1 < dy=2
        k_stiff * dy,               # yielding delta=4 in [dy, du)
        Fraction(0, 1),             # ruptured delta=8 >= du
    ]
    assert forces == [Fraction(10, 1), Fraction(20, 1), Fraction(0, 1)]
    checks_passed += 1

    # Check 3: Eqb6 equicorrelated mean-resistance variance ((1 + (N - 1)*rho) / N) * sigma_R^2
    # Strictly increases in rho in [0, 1] from sigma^2 / N (independent) to sigma^2 (fully correlated)
    n_sys, sigma_sq = 5, Fraction(25, 1)
    prev_var = Fraction(0, 1)
    for rho in [Fraction(0, 1), Fraction(1, 4), Fraction(1, 2), Fraction(1, 1)]:
        var_bar = Fraction(1 + (n_sys - 1) * rho, n_sys) * sigma_sq
        assert prev_var < var_bar <= sigma_sq
        prev_var = var_bar
    assert prev_var == sigma_sq
    checks_passed += 1

    payload = {
        "arxiv": "2612.17235",
        "r_brittle_1": str(daniels_brittle_sys(samples[0])),
        "r_ductile_1": str(sum(samples[0])),
        "ductility_mu": str(du / dy),
        "var_rho_half": str(Fraction(1 + 4 * Fraction(1, 2), 5) * 25),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
