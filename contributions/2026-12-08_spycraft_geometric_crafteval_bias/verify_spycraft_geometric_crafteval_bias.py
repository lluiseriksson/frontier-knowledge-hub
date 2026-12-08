"""Zero-float exact rational verification for arXiv:2612.11545 (SpyCraft EMA & CraftEval)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Exact EMA zero-bias theorem on stationary R
    R = Fraction(7, 3)
    for lam in (Fraction(1, 2), Fraction(4, 5), Fraction(9, 10)):
        b_tilde = Fraction(0)
        for t in range(1, 10):
            b_tilde = lam * b_tilde + (1 - lam) * R
            denom = 1 - (lam**t)
            assert b_tilde == denom * R
            assert b_tilde / denom == R
            checks += 1

    # Varying reward convex hull preservation: min(R) <= b^{(t)} <= max(R)
    Rs = [Fraction(1), Fraction(3), Fraction(2), Fraction(5), Fraction(4)]
    lam = Fraction(3, 4)
    b_t = Fraction(0)
    for t, r_cur in enumerate(Rs, 1):
        b_t = lam * b_t + (1 - lam) * r_cur
        b_corr = b_t / (1 - lam**t)
        assert min(Rs[:t]) <= b_corr <= max(Rs[:t])
        checks += 1

    # 2. CraftEval 4-way AM-GM inequality: G^4 <= ((esr + psr + amr + (100-oer))/4)^4 <= 100^4
    quads = [
        (Fraction(80), Fraction(90), Fraction(70), Fraction(10)),
        (Fraction(60), Fraction(75), Fraction(85), Fraction(25)),
        (Fraction(100), Fraction(100), Fraction(100), Fraction(0)),
    ]
    for esr, psr, amr, oer in quads:
        g4 = esr * psr * amr * (100 - oer)
        am = (esr + psr + amr + (100 - oer)) / 4
        assert 0 <= g4 <= (am**4) <= (Fraction(100) ** 4)
        if esr == psr == amr == 100 - oer:
            assert g4 == am**4
        checks += 1

    certs.append({"b_corr_last": str(b_corr), "g4_0": str(quads[0][0] * quads[0][1]), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
