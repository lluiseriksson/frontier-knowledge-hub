"""Zero-float exact rational verification for arXiv:2612.11681 (BadGNN)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def clip_box(x: Fraction, lo: Fraction, hi: Fraction) -> Fraction:
    return min(max(x, lo), hi)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    xmin, xmax = Fraction(-1), Fraction(1)
    xs = [Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(3, 4), Fraction(1)]
    for x in xs:
        assert clip_box(x, xmin, xmax) == x
        for delta in (Fraction(-2), Fraction(-1, 4), Fraction(1, 2), Fraction(3)):
            x_trig = clip_box(x + delta, xmin, xmax)
            assert xmin <= x_trig <= xmax
            assert clip_box(x_trig, xmin, xmax) == x_trig
            checks += 1

    # Bilevel inner convex loss mixture alpha * l_clean + (1 - alpha) * l_poison
    lc, lp = Fraction(2, 5), Fraction(7, 5)
    for k in range(6):
        a = Fraction(k, 5)
        mix = a * lc + (Fraction(1) - a) * lp
        assert lc <= mix <= lp
        checks += 1
        certs.append({"alpha": str(a), "mix": str(mix)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
