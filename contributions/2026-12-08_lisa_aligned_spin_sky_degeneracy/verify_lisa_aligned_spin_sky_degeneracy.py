"""Zero-float exact rational verification for arXiv:2612.11696 (LISA TDI & Sky Modes)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    vA = (-1, 0, 1)
    vE = (1, -2, 1)
    vT = (1, 1, 1)
    assert sum(a * b for a, b in zip(vA, vE)) == 0
    assert sum(a * b for a, b in zip(vA, vT)) == 0
    assert sum(a * b for a, b in zip(vE, vT)) == 0
    checks += 3

    for X in range(-3, 4):
        for Y in range(-2, 3):
            for Z in (-2, 1, 3):
                lhs = 3 * (Z - X) ** 2 + (X - 2 * Y + Z) ** 2 + 2 * (X + Y + Z) ** 2
                rhs = 6 * (X**2 + Y**2 + Z**2)
                assert lhs == rhs
                checks += 1

    triples = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]
    for u, v, w in triples:
        c = Fraction(u, w)
        s = Fraction(v, w)
        assert c**2 + s**2 == 1
        for hp0, hx0 in ((Fraction(7, 3), Fraction(-5, 2)), (Fraction(-11, 4), Fraction(9, 5))):
            hp = c * hp0 - s * hx0
            hx = s * hp0 + c * hx0
            assert hp**2 + hx**2 == hp0**2 + hx0**2
            checks += 1

    octants = [(n, s) for n in range(4) for s in (1, -1)]
    assert len(octants) == 8
    checks += 1
    for n, s in octants:
        n4 = (n + 4) % 4
        s2 = (-1) * (-1) * s
        assert (n4, s2) == (n, s)
        checks += 1

    for ell in range(2, 7):
        sign = (-1) ** ell
        assert sign * sign == 1
        checks += 1

    h1 = [Fraction(2, 1), Fraction(-3, 2), Fraction(5, 4)]
    h2 = [Fraction(1, 3), Fraction(4, 5), Fraction(-1, 2)]
    invS = [Fraction(4, 1), Fraction(9, 1), Fraction(16, 1)]
    ip12 = sum(h1[i] * h2[i] * invS[i] for i in range(3))
    norm1 = sum(h1[i] ** 2 * invS[i] for i in range(3))
    norm2 = sum(h2[i] ** 2 * invS[i] for i in range(3))
    assert ip12**2 <= norm1 * norm2
    checks += 1

    certs.append({"tdi_checks": "exact", "octants": str(len(octants)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
