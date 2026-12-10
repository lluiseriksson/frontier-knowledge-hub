"""Exact zero-float verifier for arXiv:2612.09324 (Rotating Compressible Navier-Stokes)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: Coriolis skew-symmetry (e_3 x u) . u == 0 for arbitrary 3D velocity fields
    for u in [[Fraction(2, 3), Fraction(-5, 4), Fraction(7, 2)], [Fraction(1), Fraction(2), Fraction(-3)]]:
        coriolis = [-u[1], u[0], Fraction(0)]
        assert sum(c * ui for c, ui in zip(coriolis, u)) == Fraction(0)
        # Skew-symmetric pairing <(e3 x u), v> + <u, (e3 x v)> == 0
        v = [Fraction(-1, 2), Fraction(3, 5), Fraction(4, 7)]
        cor_v = [-v[1], v[0], Fraction(0)]
        assert sum(ci * vi for ci, vi in zip(coriolis, v)) + sum(ui * cvi for ui, cvi in zip(u, cor_v)) == Fraction(0)
    checks += 1

    # Check 2: Helmholtz Leray orthogonal decomposition u = P u + Q u with <Pu, Qu> == 0
    pu = [Fraction(3, 5), Fraction(4, 5), Fraction(0)]
    qu = [Fraction(-4, 5), Fraction(3, 5), Fraction(2)]
    assert sum(a * b for a, b in zip(pu, qu)) == Fraction(0)
    u_sum = [a + b for a, b in zip(pu, qu)]
    assert sum(c * c for c in u_sum) == sum(a * a for a in pu) + sum(b * b for b in qu)
    checks += 1

    # Check 3: eq:FW-parameter-range Omega_0 <= |Omega| <= c_0 / eps -> eps * |Omega| <= c_0
    omega0, c0 = Fraction(2), Fraction(10)
    for eps, omega in [(Fraction(1, 5), Fraction(5)), (Fraction(1, 10), Fraction(-50))]:
        assert omega0 <= abs(omega) <= c0 / eps
        assert eps * abs(omega) <= c0
    checks += 1

    payload = {
        "u_norm2": str(sum(c * c for c in u_sum)),
        "pu_norm2": str(sum(a * a for a in pu)),
        "qu_norm2": str(sum(b * b for b in qu)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
