"""Zero-float exact rational verification for arXiv:2612.11610 (McCormick Gap)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mccormick_cv(x: Fraction, y: Fraction, xl: Fraction, xu: Fraction, yl: Fraction, yu: Fraction) -> Fraction:
    return max(xl * y + x * yl - xl * yl, xu * y + x * yu - xu * yu)


def mccormick_cc(x: Fraction, y: Fraction, xl: Fraction, xu: Fraction, yl: Fraction, yu: Fraction) -> Fraction:
    return min(xu * y + x * yl - xu * yl, xl * y + x * yu - xl * yu)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    xl, xu = Fraction(-1), Fraction(2)
    yl, yu = Fraction(1), Fraction(4)
    grid_x = [Fraction(-1), Fraction(0), Fraction(1), Fraction(2)]
    grid_y = [Fraction(1), Fraction(2), Fraction(3), Fraction(4)]
    gaps = []
    for x in grid_x:
        for y in grid_y:
            cv = mccormick_cv(x, y, xl, xu, yl, yu)
            cc = mccormick_cc(x, y, xl, xu, yl, yu)
            prod = x * y
            assert cv <= prod <= cc
            gap = cc - cv
            assert gap >= 0
            if x in (xl, xu) or y in (yl, yu):
                assert cv == prod == cc and gap == 0
            gaps.append(gap)
            checks += 1
    score = sum(gaps) / len(gaps)
    assert score > 0
    checks += 1
    certs.append({"n_pts": str(len(gaps)), "score": str(score)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
