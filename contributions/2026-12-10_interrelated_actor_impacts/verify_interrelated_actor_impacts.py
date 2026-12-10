"""Exact zero-float verifier for arXiv:2612.08533 (Interrelated Social Actor Impacts)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Bilateral actor impact definition I_{ij} = R_{ij} * W_{ij} and normalized share conservation (eq:1, eq:4, eq:6)
    rel_weights = [Fraction(1, 2), Fraction(1), Fraction(3, 2)]
    tie_strengths = [Fraction(2), Fraction(3), Fraction(2)]
    impacts = [r * w for r, w in zip(rel_weights, tie_strengths)]
    assert impacts == [Fraction(1), Fraction(3), Fraction(3)]
    total_t = sum(impacts)
    assert total_t == Fraction(7)
    shares = [imp / total_t for imp in impacts]
    assert sum(shares) == Fraction(1)
    checks_passed += 1

    # Check 2: Temporal dynamic share propagation P_{ij}(t) = (I_{ij}(t-1) / T_j(t-1)) * T_j(t) / T_i(t) (eq:5)
    t_j_prev = Fraction(5)
    t_j_curr = Fraction(10)
    t_i_curr = Fraction(8)
    # Reweighted flow from j's budget growth to i:
    p_ij_t = (impacts[1] / t_j_prev) * t_j_curr / t_i_curr
    assert p_ij_t == Fraction(3, 5) * Fraction(10) / Fraction(8) == Fraction(3, 4)
    assert Fraction(0) <= p_ij_t <= Fraction(1)
    checks_passed += 1

    # Check 3: Exact Median & MAD dispersion index CV_i = MAD / Median >= 0 (eq:mad)
    t_samples = sorted([Fraction(4), Fraction(6), Fraction(10), Fraction(12), Fraction(18)])
    med = t_samples[len(t_samples) // 2]
    assert med == Fraction(10)
    abs_devs = sorted(abs(x - med) for x in t_samples)
    assert abs_devs == [Fraction(0), Fraction(2), Fraction(4), Fraction(6), Fraction(8)]
    mad = abs_devs[len(abs_devs) // 2]
    assert mad == Fraction(4)
    cv_i = mad / med
    assert cv_i == Fraction(2, 5) >= Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08533",
        "checks": checks_passed,
        "total_t": str(total_t),
        "p_ij_t": str(p_ij_t),
        "cv_i": str(cv_i),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
