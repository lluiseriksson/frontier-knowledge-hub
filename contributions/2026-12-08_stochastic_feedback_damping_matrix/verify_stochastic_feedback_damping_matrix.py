"""Exact-Q verifier for 2D linear stochastic feedback damping trace, det, and discriminant (arXiv:2612.11208)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def feedback_check(kx: Fraction, gx: Fraction, kphi: Fraction, gphi: Fraction, g: Fraction, h: Fraction):
    ax = kx / gx
    aphi = kphi / gphi
    coup = (g * h) / (gx * gphi)
    tr = ax + aphi
    det = ax * aphi - coup
    disc = tr * tr - 4 * det
    assert disc == (ax - aphi) ** 2 + 4 * coup
    if coup >= 0:
        assert disc >= 0
    return {"tr": str(tr), "det": str(det), "disc": str(disc), "stable": (tr > 0 and det > 0)}


def main() -> None:
    cases = [
        (Fraction(6, 1), Fraction(2, 1), Fraction(4, 1), Fraction(2, 1), Fraction(1, 1), Fraction(1, 1)),
        (Fraction(5, 1), Fraction(1, 1), Fraction(5, 1), Fraction(1, 1), Fraction(0, 1), Fraction(3, 1)),
        (Fraction(4, 1), Fraction(1, 1), Fraction(4, 1), Fraction(1, 1), Fraction(3, 1), Fraction(-3, 1)),
    ]
    out = [feedback_check(*c) for c in cases]
    assert out[0]["stable"] is True and out[1]["disc"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
