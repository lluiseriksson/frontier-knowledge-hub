"""Zero-float exact-Q verifier for arXiv:2612.11400 (Dual-Distance pCO2 Metric)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def trend_dist(ti: Fraction, tj: Fraction, t_span: Fraction) -> Fraction:
    assert t_span > 0
    return abs(ti - tj) / t_span


def phase_dist_sq(p1: tuple[Fraction, Fraction], p2: tuple[Fraction, Fraction]) -> Fraction:
    dx = p1[0] - p2[0]
    dy = p1[1] - p2[1]
    return Fraction(1, 4) * (dx * dx + dy * dy)


def main() -> None:
    triples = [
        (Fraction(1), Fraction(4), Fraction(9), Fraction(10)),
        (Fraction(0), Fraction(5), Fraction(5), Fraction(10)),
        (Fraction(2), Fraction(7), Fraction(15), Fraction(20)),
    ]
    # Pythagorean unit circle points: (1,0), (3/5, 4/5), (-5/13, 12/13)
    circ = [
        (Fraction(1), Fraction(0)),
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(-5, 13), Fraction(12, 13)),
    ]
    digests = []
    for i, (t1, t2, t3, t_span) in enumerate(triples):
        d12 = trend_dist(t1, t2, t_span)
        d23 = trend_dist(t2, t3, t_span)
        d13 = trend_dist(t1, t3, t_span)
        assert d13 <= d12 + d23
        assert trend_dist(t1, t1, t_span) == Fraction(0)
        assert d12 == trend_dist(t2, t1, t_span)
        p_a, p_b = circ[i % 3], circ[(i + 1) % 3]
        assert p_a[0] ** 2 + p_a[1] ** 2 == Fraction(1)
        assert p_b[0] ** 2 + p_b[1] ** 2 == Fraction(1)
        pds = phase_dist_sq(p_a, p_b)
        assert Fraction(0) <= pds <= Fraction(1)
        digests.append({
            "d13": f"{d13.numerator}/{d13.denominator}",
            "pds": f"{pds.numerator}/{pds.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(triples)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
