"""Zero-float exact rational verification for arXiv:2612.11708 (Operator-Graph Bayes Nets)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def apply_kernel(K: list[list[Fraction]], nu: list[Fraction]) -> list[Fraction]:
    # (T nu)_b = sum_a K[a][b] * nu[a], where each row sum_b K[a][b] = 1
    nB = len(K[0])
    return [sum(K[a][b] * nu[a] for a in range(len(nu))) for b in range(nB)]


def compose_kernels(K1: list[list[Fraction]], K2: list[list[Fraction]]) -> list[list[Fraction]]:
    nA = len(K1)
    nB = len(K1[0])
    nC = len(K2[0])
    return [[sum(K1[a][b] * K2[b][c] for b in range(nB)) for c in range(nC)] for a in range(nA)]


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    K1 = [
        [Fraction(1, 3), Fraction(2, 3), Fraction(0)],
        [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)],
    ]
    K2 = [
        [Fraction(3, 5), Fraction(2, 5)],
        [Fraction(1, 4), Fraction(3, 4)],
        [Fraction(1, 2), Fraction(1, 2)],
    ]
    K3 = [
        [Fraction(4, 7), Fraction(3, 7)],
        [Fraction(2, 9), Fraction(7, 9)],
    ]
    for K in (K1, K2, K3):
        for row in K:
            assert sum(row) == 1
            assert all(x >= 0 for x in row)
            checks += 1

    # 1. Push-forward mass conservation & L1 contraction on signed measures
    nu_pos = [Fraction(2, 5), Fraction(3, 5)]
    out_pos = apply_kernel(K1, nu_pos)
    assert all(x >= 0 for x in out_pos) and sum(out_pos) == sum(nu_pos) == 1
    checks += 1

    nu_signed = [Fraction(3, 4), Fraction(-5, 4)]
    out_signed = apply_kernel(K1, nu_signed)
    assert sum(out_signed) == sum(nu_signed)
    assert sum(abs(x) for x in out_signed) <= sum(abs(x) for x in nu_signed)
    checks += 2

    # 2. Chapman-Kolmogorov associativity (T3 o T2) o T1 == T3 o (T2 o T1)
    K12 = compose_kernels(K1, K2)
    K23 = compose_kernels(K2, K3)
    assert compose_kernels(K12, K3) == compose_kernels(K1, K23)
    assert apply_kernel(K12, nu_pos) == apply_kernel(K2, apply_kernel(K1, nu_pos))
    checks += 2

    # 3. Graph extension & marginalization identity: Pi_{A U {v} -> {v}} o E_v^A = T_v o Pi_{A -> Pa(v)}
    # Suppose A = {X, Y}, Pa(v) = {X}, joint nu_XY on 2x2 states
    nu_XY = [
        [Fraction(1, 5), Fraction(3, 10)],
        [Fraction(1, 4), Fraction(1, 4)],
    ]
    # E_v^A nu(x, y, v) = nu_XY[x][y] * K_v[x][v]
    Kv = [
        [Fraction(2, 3), Fraction(1, 3)],
        [Fraction(1, 5), Fraction(4, 5)],
    ]
    marg_v_ext = [
        sum(nu_XY[x][y] * Kv[x][v] for x in range(2) for y in range(2))
        for v in range(2)
    ]
    nu_X = [sum(nu_XY[x]) for x in range(2)]
    tv_proj = apply_kernel(Kv, nu_X)
    assert marg_v_ext == tv_proj and sum(marg_v_ext) == 1
    checks += 1

    # 4. Convexity of kernels & affine linearity of joint distribution
    Kv_alt = [
        [Fraction(1, 2), Fraction(1, 2)],
        [Fraction(2, 5), Fraction(3, 5)],
    ]
    for lam in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        Kmix = [[lam * Kv[r][c] + (1 - lam) * Kv_alt[r][c] for c in range(2)] for r in range(2)]
        for row in Kmix:
            assert sum(row) == 1 and all(z >= 0 for z in row)
        res_mix = apply_kernel(Kmix, nu_X)
        r1 = apply_kernel(Kv, nu_X)
        r2 = apply_kernel(Kv_alt, nu_X)
        assert res_mix == [lam * r1[i] + (1 - lam) * r2[i] for i in range(2)]
        checks += 1

    certs.append({"tv_proj_0": str(tv_proj[0]), "comp_00": str(K12[0][0]), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
