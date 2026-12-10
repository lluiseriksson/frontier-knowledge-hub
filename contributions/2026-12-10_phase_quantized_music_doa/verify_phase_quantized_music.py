"""Exact Gaussian-integer & rational verifier for phase-quantized MUSIC subspaces (arXiv:2612.09644)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction

Cpx = tuple[Fraction, Fraction]  # exact (re, im) in Q[i]


def c_add(a: Cpx, b: Cpx) -> Cpx:
    return (a[0] + b[0], a[1] + b[1])


def c_sub(a: Cpx, b: Cpx) -> Cpx:
    return (a[0] - b[0], a[1] - b[1])


def c_mul(a: Cpx, b: Cpx) -> Cpx:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_conj(a: Cpx) -> Cpx:
    return (a[0], -a[1])


def c_norm_sq(a: Cpx) -> Fraction:
    return a[0] * a[0] + a[1] * a[1]


def main() -> None:
    checks = 0

    # Check 1: Q-ary PSK phase constellation |q|^2 conservation (Q=4 rotated lattice (+-1, +-1) has |z|^2 == 2 identically)
    const_q4 = [
        (Fraction(1), Fraction(1)),
        (Fraction(-1), Fraction(1)),
        (Fraction(-1), Fraction(-1)),
        (Fraction(1), Fraction(-1)),
    ]
    assert all(c_norm_sq(z) == Fraction(2) for z in const_q4)
    # 90-degree rotation symmetry i * z maps constellation onto itself!
    j_unit = (Fraction(0), Fraction(1))
    for k in range(4):
        assert c_mul(j_unit, const_q4[k]) == const_q4[(k + 1) % 4]
    # Gaussian-integer norm multiplicativity |z1 * z2|^2 == |z1|^2 * |z2|^2
    for z1 in const_q4:
        for z2 in [(Fraction(3, 2), Fraction(-1, 2)), (Fraction(2), Fraction(1))]:
            assert c_norm_sq(c_mul(z1, z2)) == c_norm_sq(z1) * c_norm_sq(z2)
    checks += 1

    # Check 2: Exact sample quantized covariance R_z = (1/T) Z Z^H Hermiticity, trace M*|c|^2, & PSD form v^H R_z v >= 0
    # M = 3 sensors, T = 4 snapshots built from constant-modulus constellation points in const_q4
    z_mat = [
        [const_q4[0], const_q4[1], const_q4[2], const_q4[3]],
        [const_q4[1], const_q4[2], const_q4[0], const_q4[3]],
        [const_q4[2], const_q4[0], const_q4[3], const_q4[1]],
    ]
    m_ant, t_snap = 3, 4
    r_z: list[list[Cpx]] = [[(Fraction(0), Fraction(0)) for _ in range(m_ant)] for _ in range(m_ant)]
    for i in range(m_ant):
        for j in range(m_ant):
            acc = (Fraction(0), Fraction(0))
            for t in range(t_snap):
                acc = c_add(acc, c_mul(z_mat[i][t], c_conj(z_mat[j][t])))
            r_z[i][j] = (acc[0] / Fraction(t_snap), acc[1] / Fraction(t_snap))
    # Verify Hermiticity R_z[i][j] == conj(R_z[j][i]) & constant diagonal == 2 => Tr(R_z) == 6
    for i in range(m_ant):
        assert r_z[i][i] == (Fraction(2), Fraction(0))
        for j in range(m_ant):
            assert r_z[i][j] == c_conj(r_z[j][i])
    # Verify exact quadratic form v^H R_z v == (1/T) sum_t |<z_t, v>|^2 >= 0 for probe vector v
    v_probe = [(Fraction(1), Fraction(-1)), (Fraction(2), Fraction(0)), (Fraction(0), Fraction(1, 2))]
    quad_lhs = (Fraction(0), Fraction(0))
    for i in range(m_ant):
        for j in range(m_ant):
            quad_lhs = c_add(quad_lhs, c_mul(c_mul(c_conj(v_probe[i]), r_z[i][j]), v_probe[j]))
    assert quad_lhs[1] == Fraction(0)
    quad_rhs = Fraction(0)
    for t in range(t_snap):
        inner = (Fraction(0), Fraction(0))
        for i in range(m_ant):
            inner = c_add(inner, c_mul(c_conj(z_mat[i][t]), v_probe[i]))
        quad_rhs += c_norm_sq(inner) / Fraction(t_snap)
    assert quad_lhs[0] == quad_rhs > Fraction(0)
    checks += 1

    # Check 3: MUSIC subspace orthogonality U_n^H a(theta_k) = 0 at exact steering DoA (broadside & endfire on half-wave ULA)
    # At sin(theta_1) = 0 -> a1 = [1, 1, 1]; sin(theta_2) = 1 -> a2 = [1, -1, 1]; noise subspace span u_n = [1, 0, -1]
    a1 = [(Fraction(1), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(1), Fraction(0))]
    a2 = [(Fraction(1), Fraction(0)), (Fraction(-1), Fraction(0)), (Fraction(1), Fraction(0))]
    u_n = [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(0)), (Fraction(-1), Fraction(0))]
    assert sum(u_n[i][0] * a1[i][0] for i in range(3)) == Fraction(0)
    assert sum(u_n[i][0] * a2[i][0] for i in range(3)) == Fraction(0)
    # Off-target direction a3 = [1, j, -1] gives nonzero pseudo-spectrum denominator |u_n^H a3|^2 = 4 > 0
    a3 = [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)), (Fraction(-1), Fraction(0))]
    denom_a3 = c_norm_sq(tuple(sum(c_mul(c_conj(u_n[i]), a3[i])[k] for i in range(3)) for k in range(2)))
    assert denom_a3 == Fraction(4) > Fraction(0)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09644",
        "checks": checks,
        "trace_rz": "6",
        "quad_val": str(quad_rhs),
        "denom_a3": str(denom_a3),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
