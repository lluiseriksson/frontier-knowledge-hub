"""Exact-Q verifier for photonic photodiode rank-1 kernel |w1 x1 + w2 x2|^2 = |w1 x1|^2 + |w2 x2|^2 + 2 Re((w1 x1)(w2 x2)*) (arXiv:2612.11161)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cmul(z1: tuple[Fraction, Fraction], z2: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def cnorm2(z: tuple[Fraction, Fraction]) -> Fraction:
    return z[0] * z[0] + z[1] * z[1]


def photonic_check(w1: tuple[Fraction, Fraction], x1: tuple[Fraction, Fraction], w2: tuple[Fraction, Fraction], x2: tuple[Fraction, Fraction]):
    z1 = cmul(w1, x1)
    z2 = cmul(w2, x2)
    z = (z1[0] + z2[0], z1[1] + z2[1])
    q_total = cnorm2(z)
    re_cross = z1[0] * z2[0] + z1[1] * z2[1]
    assert q_total == cnorm2(z1) + cnorm2(z2) + 2 * re_cross
    assert q_total == cnorm2(w1) * cnorm2(x1) + cnorm2(w2) * cnorm2(x2) + 2 * re_cross
    assert q_total >= 0
    return {"q_total": str(q_total), "re_cross": str(re_cross), "diag": str(cnorm2(z1) + cnorm2(z2))}


def main() -> None:
    cases = [
        ((Fraction(1), Fraction(2)), (Fraction(3), Fraction(-1)), (Fraction(2), Fraction(1)), (Fraction(1), Fraction(1))),
        ((Fraction(1), Fraction(0)), (Fraction(2), Fraction(3)), (Fraction(-1), Fraction(0)), (Fraction(2), Fraction(3))),
        ((Fraction(3, 2), Fraction(1, 2)), (Fraction(1), Fraction(1)), (Fraction(0), Fraction(1)), (Fraction(2), Fraction(-1))),
    ]
    out = [photonic_check(*c) for c in cases]
    assert out[1]["q_total"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
