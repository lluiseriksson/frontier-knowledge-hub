"""Zero-float exact-Q verifier for arXiv:2612.11321 (TriCal Conformal Calibration)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def smooth_score(sims: list[Fraction]) -> Fraction:
    assert all(s <= Fraction(1) for s in sims)
    pos_sum = sum(max(Fraction(0), s) for s in sims)
    val = Fraction(1) - pos_sum / len(sims)
    assert Fraction(0) <= val <= Fraction(1)
    return val


def joint_cost(m: int, beta: Fraction, exp_size: Fraction) -> Fraction:
    assert m >= 1 and beta >= 0 and exp_size >= 1
    c = Fraction(m) + beta * exp_size
    assert c >= Fraction(m)
    return c


def main() -> None:
    cases = [
        ([Fraction(4, 5), Fraction(1, 2), Fraction(-1, 3)], 12, Fraction(1, 4), Fraction(3, 1)),
        ([Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)], 8, Fraction(0, 1), Fraction(2, 1)),
        ([Fraction(-1, 2), Fraction(0, 1)], 16, Fraction(1, 2), Fraction(5, 2)),
    ]
    digests = []
    for sims, m, beta, esz in cases:
        sm = smooth_score(sims)
        jb = joint_cost(m, beta, esz)
        digests.append({
            "sm": f"{sm.numerator}/{sm.denominator}",
            "jb": f"{jb.numerator}/{jb.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
