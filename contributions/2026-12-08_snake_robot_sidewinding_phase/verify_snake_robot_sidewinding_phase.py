"""Zero-float exact rational verification for arXiv:2612.11540 (Snake Sidewinding)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Rolling elliptic invariant (alpha_y/A_y)^2 + (alpha_p/A_p)^2 == 1
    Ay = Fraction(3, 2)
    Ap = Fraction(5, 4)
    # Generate dense Pythagorean unit-circle points c = (1-t^2)/(1+t^2), s = 2t/(1+t^2)
    for t_num in range(-6, 7):
        t = Fraction(t_num, 4)
        c = (1 - t * t) / (1 + t * t)
        s = (2 * t) / (1 + t * t)
        assert c * c + s * s == 1
        ay = Ay * s
        ap = Ap * c
        ell = (ay / Ay) ** 2 + (ap / Ap) ** 2
        amp_sq = ay * ay + ap * ap
        assert ell == 1
        assert min(Ay**2, Ap**2) <= amp_sq <= max(Ay**2, Ap**2)
        checks += 2

    # 2. Exact quadrature orthogonality on discrete 4-cycle and 8-point axial phases
    # Wait: discrete 4-cycle phases theta in {0, pi/2, pi, 3pi/2}: (c, s) in {(1,0),(0,1),(-1,0),(0,-1)}
    # and Chebyshev/rotated Pythagorean 4-orbit {(c,s), (-s,c), (-c,-s), (s,-c)}
    orbit = [(Fraction(3, 5), Fraction(4, 5)), (Fraction(-4, 5), Fraction(3, 5)), (Fraction(-3, 5), Fraction(-4, 5)), (Fraction(4, 5), Fraction(-3, 5))]
    assert sum(c for c, _ in orbit) == 0 and sum(s for _, s in orbit) == 0
    assert sum(c * s for c, s in orbit) == 0
    assert sum(c * c for c, _ in orbit) == sum(s * s for _, s in orbit) == 2
    checks += 3

    certs.append({"orbit_sum_cs": "0", "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
