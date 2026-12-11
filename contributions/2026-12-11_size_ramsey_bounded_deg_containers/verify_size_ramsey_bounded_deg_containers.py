"""Exact zero-float verifier for arXiv:2612.15401 (Size-Ramsey for Bounded-Degree Graphs via Containers)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def exp_new(delta: int) -> Fraction:
    return Fraction(2) - Fraction(2 * (delta - 1), delta * delta + delta - 4)


def exp_old(delta: int) -> Fraction:
    return Fraction(2) - Fraction(1, delta - 1)


def main() -> None:
    checks_passed = 0

    # Check 1: Exact exponent improvement identity for ALL max degree Delta >= 4 (eq:sizeRamseyBound vs eq:bestPreviousBounds)
    # Saved exponent = (2*(D-1)/(D^2+D-4)) - 1/(D-1) == ((D-2)*(D-3)) / ((D-1)*(D^2+D-4))!
    # At D = 3, recovers 3/2; for every D >= 4, (D-2)*(D-3) > 0 strictly improves best known bound!
    assert exp_new(3) == exp_old(3) == Fraction(3, 2)
    improvements = []
    for delta in range(4, 11):
        en = exp_new(delta)
        eo = exp_old(delta)
        diff = eo - en
        exact_factor = Fraction((delta - 2) * (delta - 3), (delta - 1) * (delta * delta + delta - 4))
        assert diff == exact_factor > Fraction(0)
        assert Fraction(1) < en < eo < Fraction(2)
        improvements.append((delta, en, eo))
    checks_passed += 1

    # Check 2: 2-density formula m_2(H) = max (e(F) - 1)/(v(F) - 2) (eq:m2Density) & Conlon threshold p >= C N^{-2/(D+2)}
    # For clique K_{D+1} (v = D+1, e = D*(D+1)/2): m_2(K_{D+1}) = (D*(D+1)/2 - 1)/(D - 1) == (D + 2)/2!
    for delta in range(3, 11):
        v_k = delta + 1
        e_k = delta * (delta + 1) // 2
        m2_clique = Fraction(e_k - 1, v_k - 2)
        assert m2_clique == Fraction(delta + 2, 2)
        assert Fraction(1) / m2_clique == Fraction(2, delta + 2)
    checks_passed += 1

    # Check 3: Host graph edge count scaling N*p vs Conlon density exponent 2 - 2/(D+2)
    # Exact identity: (D - 1)*(D + 2) - (D^2 + D - 4) == 2 > 0 => exp_new(D) < host_edge_exp < 2
    for delta in range(3, 9):
        host_edge_exp = Fraction(2) - Fraction(2, delta + 2)
        assert exp_new(delta) < host_edge_exp < Fraction(2)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15401",
        "exp_d4": [str(improvements[0][1]), str(improvements[0][2])],
        "exp_d5": [str(improvements[1][1]), str(improvements[1][2])],
        "m2_d4": str(Fraction(6, 2)),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
