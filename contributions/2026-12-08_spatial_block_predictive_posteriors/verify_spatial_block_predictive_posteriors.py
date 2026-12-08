"""Zero-float exact rational verification for arXiv:2612.11689 (SB-BPP)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def w_quintic(u: Fraction) -> Fraction:
    return 10 * u**3 - 15 * u**4 + 6 * u**5


def w_quintic_d1(u: Fraction) -> Fraction:
    return 30 * u**2 - 60 * u**3 + 30 * u**4


def w_quintic_d2(u: Fraction) -> Fraction:
    return 60 * u - 180 * u**2 + 120 * u**3


def mat_vec(m: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(row[j] * v[j] for j in range(len(v))) for row in m]


def mat_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    m = len(b[0])
    k = len(b)
    return [[sum(a[i][t] * b[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def inv_lower_unit(L: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(L)
    inv = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i):
            s = sum(L[i][k] * inv[k][j] for k in range(j, i))
            inv[i][j] = -s
    return inv


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    assert w_quintic(Fraction(0)) == 0
    assert w_quintic(Fraction(1)) == 1
    assert w_quintic(Fraction(1, 2)) == Fraction(1, 2)
    assert w_quintic_d1(Fraction(0)) == 0 and w_quintic_d1(Fraction(1)) == 0
    assert w_quintic_d2(Fraction(0)) == 0 and w_quintic_d2(Fraction(1)) == 0
    checks += 7

    for num in range(0, 11):
        u = Fraction(num, 10)
        assert w_quintic(u) + w_quintic(1 - u) == 1
        assert 0 <= w_quintic(u) <= 1
        assert w_quintic_d1(u) >= 0
        checks += 3

    for psi_num in range(1, 6):
        psi = Fraction(psi_num, 6)
        sL = Fraction(7, 3)
        sR = Fraction(5, 2)
        for rho_num in range(-4, 5):
            rho = Fraction(rho_num, 4)
            var_mix = (psi**2) * (sL**2) + ((1 - psi) ** 2) * (sR**2) + 2 * psi * (1 - psi) * rho * sL * sR
            var_como = (psi * sL + (1 - psi) * sR) ** 2
            gap = var_como - var_mix
            assert gap == 2 * psi * (1 - psi) * (1 - rho) * sL * sR
            assert gap >= 0
            checks += 1

    L = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(-1, 2), Fraction(1), Fraction(0)],
        [Fraction(-1, 4), Fraction(-1, 3), Fraction(1)],
    ]
    d = [Fraction(2), Fraction(3, 2), Fraction(5, 4)]
    Linv = inv_lower_unit(L)
    LinvD = [[Linv[i][j] * d[j] for j in range(3)] for i in range(3)]
    LinvT = [[Linv[j][i] for j in range(3)] for i in range(3)]
    Sigma = mat_mul(LinvD, LinvT)
    for a0 in (-2, 1):
        for a1 in (-1, 3):
            for a2 in (1, 2):
                a = [Fraction(a0), Fraction(a1), Fraction(a2)]
                sa = mat_vec(Sigma, a)
                quad = sum(a[i] * sa[i] for i in range(3))
                u = mat_vec(LinvT, a)
                quad_diag = sum(d[j] * (u[j] ** 2) for j in range(3))
                assert quad == quad_diag
                assert quad > 0
                checks += 1

    for rho in (Fraction(1, 5), Fraction(1, 2), Fraction(3, 4)):
        lrv_ratio = Fraction(1) + 2 * rho * Fraction(4, 5)
        assert lrv_ratio > 1
        checks += 1

    certs.append({"w_half": str(w_quintic(Fraction(1, 2))), "sigma_00": str(Sigma[0][0]), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
