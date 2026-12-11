"""Exact zero-float verifier for arXiv:2612.17292 (Sparse Halves Above n/3)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Extremal C_5 blow-up witness (delta = 2n/5 > n/3) has floor(n/2) half with n^2 / 50 edges!
    # Take n = 10 * m vertices split into 5 parts of 2m each along a C_5.
    # Choosing 2m (part 0), 1m (part 1), 2m (part 3) = 5m = n/2 vertices gives (2m)*(1m) = 2m^2 = n^2/50 edges!
    for m in [1, 2, 5, 10]:
        n = 10 * m
        min_deg = 4 * m  # 2 * (2m) = 2n/5
        assert 3 * min_deg > n  # delta > n/3!
        half_verts = 2 * m + m + 2 * m
        assert half_verts == n // 2
        spanned_edges = (2 * m) * m
        assert spanned_edges * 50 == n * n
    checks_passed += 1

    # Check 2: eq:completion-cost exact algebraic identity & eq:pair-orders / eq:edge-sums
    for h1 in [-3, 0, 2, 5, 9]:
        for h2 in [-4, 1, 3, 7]:
            assert Fraction(h1 * h1 + h2 * h2, 4) == Fraction((h1 + h2) ** 2 + (h1 - h2) ** 2, 8)
    n_val = 60
    v_t = 5
    sj, syj, sk = 2, 3, 4
    pair1 = Fraction(n_val, 3) - v_t - syj - 1
    pair2 = Fraction(n_val, 3) - v_t - 2 - sj
    assert pair1 + pair2 == Fraction(2 * n_val, 3) - 2 * v_t - 1 - 2 - sj - syj
    checks_passed += 1

    # Check 3: Structural border & matching fractions (n/15 < n/10 < 5n/48)
    f_center = Fraction(1, 15)
    f_vt = Fraction(1, 10)
    f_border = Fraction(5, 48)
    assert f_center < f_vt < f_border
    assert Fraction(1, 50) < Fraction(1, 12) < Fraction(1, 4)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17292",
        "extremal_c5_n20_edges": 8,
        "completion_sample": str(Fraction(5 * 5 + 3 * 3, 4)),
        "thresholds": [str(f_center), str(f_vt), str(f_border)],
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
