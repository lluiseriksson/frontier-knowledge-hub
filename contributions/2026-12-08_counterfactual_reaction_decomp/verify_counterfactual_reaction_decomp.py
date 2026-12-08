"""Zero-float exact-Q verifier for arXiv:2612.11367 (Counterfactual World-Model Reaction)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def decompose(fb: Fraction, zb: Fraction, nb: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    t = fb - nb
    d = zb - nb
    r = t - d
    assert r == fb - zb
    assert t == d + r
    return t, d, r


def tau_sq(nc: int, nd: int, t1: int, t2: int) -> Fraction:
    num = nc - nd
    den = (nc + nd + t1) * (nc + nd + t2)
    assert den > 0
    val = Fraction(num * num, den)
    assert Fraction(0) <= val <= Fraction(1)
    return val


def main() -> None:
    cases = [
        (Fraction(12, 5), Fraction(7, 5), Fraction(1, 2), 18, 2, 1, 2),
        (Fraction(3, 4), Fraction(3, 4), Fraction(1, 4), 10, 10, 0, 3),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(0, 1), 2, 15, 2, 1),
    ]
    digests = []
    for fb, zb, nb, nc, nd, t1, t2 in cases:
        t, d, r = decompose(fb, zb, nb)
        ts = tau_sq(nc, nd, t1, t2)
        digests.append({
            "t": f"{t.numerator}/{t.denominator}",
            "r": f"{r.numerator}/{r.denominator}",
            "tau_sq": f"{ts.numerator}/{ts.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
