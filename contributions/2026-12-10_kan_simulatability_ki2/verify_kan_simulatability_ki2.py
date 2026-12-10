"""Exact zero-float verifier for arXiv:2612.08695 (KAN Simulatability Indices KI^2)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: KI_n <= KI_e <= min(F, S) <= 1 and KI_n <= k / (k + n) across models (eq:ki, prop:main)
    k = Fraction(4)
    cases = [
        (Fraction(9, 10), Fraction(4, 5), 6),
        (Fraction(3, 4), Fraction(2, 3), 8),
        (Fraction(1), Fraction(1), 4),
    ]
    ki_vals = []
    for f_idx, s_idx, n_edges in cases:
        ki_e = f_idx * s_idx
        size_factor = k / (k + Fraction(n_edges))
        ki_n = ki_e * size_factor
        assert Fraction(0) <= ki_n <= ki_e <= min(f_idx, s_idx) <= Fraction(1)
        assert ki_n <= size_factor
        ki_vals.append((ki_e, ki_n))
    # Cross-model equivalence: KI_n(a) > KI_n(b) <=> F_a*S_a/(F_b*S_b) > (k+n_a)/(k+n_b)
    (ke_a, kn_a), (ke_b, kn_b) = ki_vals[0], ki_vals[1]
    assert (kn_a > kn_b) == ((ke_a / ke_b) > ((k + Fraction(6)) / (k + Fraction(8))))
    checks_passed += 1

    # Check 2: Fidelity index F & complexity penalty S = 1 - (1/n) sum mu_e bounds (eq:F, eq:S)
    mus = [Fraction(1, 5), Fraction(1, 4), Fraction(3, 20), Fraction(1, 5)]
    n_live = len(mus)
    s_comp = Fraction(1) - sum(mus) / Fraction(n_live)
    assert s_comp == Fraction(4, 5)
    assert Fraction(0) <= s_comp <= Fraction(1)
    rms_gap, std_n = Fraction(1, 10), Fraction(1)
    f_comp = max(Fraction(0), Fraction(1) - rms_gap / std_n)
    assert f_comp == Fraction(9, 10)
    checks_passed += 1

    # Check 3: Layerwise error propagation e^L <= sum (prod Lambda) d^m (prop:bound)
    lambdas = [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)]
    ds = [Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)]
    e = Fraction(0)
    for lam, d in zip(lambdas, ds):
        e = lam * e + d
    # Check manual explicit sum: d1*(lam2*lam3) + d2*(lam3) + d3 = (1/10)*(1/2 + 3/4 + 1) = 9/40!
    explicit_sum = ds[0] * lambdas[1] * lambdas[2] + ds[1] * lambdas[2] + ds[2]
    assert e == explicit_sum == Fraction(9, 40)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08695",
        "checks": checks_passed,
        "ki_n0": str(ki_vals[0][1]),
        "e_final": str(e),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
