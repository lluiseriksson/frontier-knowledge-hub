"""Zero-float exact rational verification for arXiv:2612.11544 (Soft EHL Lubrication)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def face_mobility(h1: Fraction, h2: Fraction) -> Fraction:
    a, b = h1**3, h2**3
    return (2 * a * b) / (a + b)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Harmonic-mean face mobility bounds and exact AM-HM identity
    heights = [Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]
    for h1 in heights:
        for h2 in heights:
            a, b = h1**3, h2**3
            me = face_mobility(h1, h2)
            am = (a + b) / 2
            assert me == face_mobility(h2, h1)
            assert min(a, b) <= me <= am <= max(a, b)
            assert am - me == ((a - b) ** 2) / (2 * (a + b))
            checks += 3

    # 2. 2D 3x3 finite-volume divergence telescoping to boundary fluxes
    # Face fluxes Fx[i][j] for i in 0..3, j in 0..2; Fy[i][j] for i in 0..2, j in 0..3
    Fx = [[Fraction(i + 2 * j + 1, 5) for j in range(3)] for i in range(4)]
    Fy = [[Fraction(3 * i - j + 2, 7) for j in range(4)] for i in range(3)]
    div_sum = Fraction(0)
    for i in range(3):
        for j in range(3):
            div_ij = (Fx[i + 1][j] - Fx[i][j]) + (Fy[i][j + 1] - Fy[i][j])
            div_sum += div_ij
    bnd_flux = sum(Fx[3][j] - Fx[0][j] for j in range(3)) + sum(Fy[i][3] - Fy[i][0] for i in range(3))
    assert div_sum == bnd_flux
    checks += 1

    # 3. Single-layer symmetric compliance bilinear form <q, C p> == <p, C q>
    # C_ij = 1 / dist_ij on 3 non-collinear grid nodes -> exact rational symmetric matrix
    C = [
        [Fraction(2), Fraction(1, 2), Fraction(1, 3)],
        [Fraction(1, 2), Fraction(2), Fraction(1, 2)],
        [Fraction(1, 3), Fraction(1, 2), Fraction(2)],
    ]
    p = [Fraction(3, 4), Fraction(-1, 2), Fraction(5, 6)]
    q = [Fraction(1, 3), Fraction(2, 5), Fraction(-1, 4)]
    cp = [sum(C[i][j] * p[j] for j in range(3)) for i in range(3)]
    cq = [sum(C[i][j] * q[j] for j in range(3)) for i in range(3)]
    assert sum(q[i] * cp[i] for i in range(3)) == sum(p[i] * cq[i] for i in range(3))
    checks += 1

    certs.append({"me_half_1": str(face_mobility(Fraction(1, 2), Fraction(1))), "bnd_flux": str(bnd_flux), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
