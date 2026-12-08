"""Zero-float exact-Q verifier for arXiv:2612.11293 (SS 433 Polarisation Dilution)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def total_pd_sq(fs: list[Fraction], ps: list[Fraction], phis: list[tuple[Fraction, Fraction]]) -> tuple[Fraction, Fraction]:
    # phis[i] = (cos 2*psi_i, sin 2*psi_i) on rational unit circle
    assert all(f >= 0 and p >= 0 for f, p in zip(fs, ps))
    assert sum(fs) <= Fraction(1)
    assert all(c * c + s * s == Fraction(1) for c, s in phis)
    q_tot = sum(f * p * c for f, p, (c, _) in zip(fs, ps, phis))
    u_tot = sum(f * p * s for f, p, (_, s) in zip(fs, ps, phis))
    pd_sq = q_tot * q_tot + u_tot * u_tot
    bound_sq = sum(f * p for f, p in zip(fs, ps)) ** 2
    assert pd_sq <= bound_sq
    return pd_sq, bound_sq


def main() -> None:
    c34 = (Fraction(3, 5), Fraction(4, 5))
    c512 = (Fraction(5, 13), Fraction(12, 13))
    c_opp = (Fraction(-3, 5), Fraction(-4, 5))
    cases = [
        ([Fraction(1, 5), Fraction(1, 2)], [Fraction(3, 20), Fraction(1, 25)], [c34, c512]),
        ([Fraction(1, 4), Fraction(1, 4)], [Fraction(1, 10), Fraction(1, 10)], [c34, c_opp]),
        ([Fraction(1, 3), Fraction(1, 3)], [Fraction(1, 10), Fraction(1, 20)], [c34, c34]),
    ]
    digests = []
    for fs, ps, phis in cases:
        pd2, b2 = total_pd_sq(fs, ps, phis)
        digests.append({
            "pd_sq": f"{pd2.numerator}/{pd2.denominator}",
            "bound_sq": f"{b2.numerator}/{b2.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
