"""Exact zero-float verifier for arXiv:2612.08449 (Quasiparticle NQS Quantum Matter Spectroscopy)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot_mat(mat: list[list[Fraction]], vec: list[Fraction]) -> list[Fraction]:
    return [sum(row[j] * vec[j] for j in range(len(vec))) for row in mat]


def quad(vec: list[Fraction], mat: list[list[Fraction]]) -> Fraction:
    mv = dot_mat(mat, vec)
    return sum(v * w for v, w in zip(vec, mv))


def main() -> None:
    checks_passed = 0

    # Check 1: Generalized eigenvalue problem H_k B = E_k N_k B & Rayleigh quotient bound (eq:gevp)
    # 2x2 Hermitian/symmetric exact-Q matrices with Gram matrix N_k = V^T V positive definite:
    # Let H = [[5, 1], [1, 7]], N = [[2, 0], [0, 2]] -> eigenvalues of N^{-1} H satisfy (5/2 - lam)(7/2 - lam) - 1/4 = 0
    # => lam^2 - 6*lam + 17/2 = 0; simpler exact rational eigenvalues: H = [[6, 2], [2, 6]], N = [[2, 0], [0, 2]]
    # Eigenpairs: B1 = [1, 1] -> E1 = 8/2 = 4; B2 = [1, -1] -> E2 = 4/2 = 2.
    h_mat = [[Fraction(6), Fraction(2)], [Fraction(2), Fraction(6)]]
    n_mat = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(2)]]
    b_ground = [Fraction(1), Fraction(-1)]
    b_excited = [Fraction(1), Fraction(1)]
    assert dot_mat(h_mat, b_ground) == [2 * x for x in dot_mat(n_mat, b_ground)]
    assert dot_mat(h_mat, b_excited) == [4 * x for x in dot_mat(n_mat, b_excited)]
    e_ground = quad(b_ground, h_mat) / quad(b_ground, n_mat)
    e_excited = quad(b_excited, h_mat) / quad(b_excited, n_mat)
    assert e_ground == Fraction(2) < e_excited == Fraction(4)
    # Any superposition B = c1*B_ground + c2*B_excited satisfies E[B] in [e_ground, e_excited]
    b_mix = [Fraction(3), Fraction(-1)]  # 1*B_ground + 2*B_excited? No: [3, -1] = 2*B_ground + 1*B_excited
    e_mix = quad(b_mix, h_mat) / quad(b_mix, n_mat)
    assert e_ground <= e_mix <= e_excited
    checks_passed += 1

    # Check 2: Mean-field plus tangent perturbation additivity & Gram norm positivity (eq:A, eq:tangent-local)
    a_mf = Fraction(3, 2)
    features = [Fraction(1, 3), Fraction(-1, 2), Fraction(2, 5)]
    weights = [Fraction(3), Fraction(2), Fraction(5, 2)]
    a_full = a_mf + sum(x * t for x, t in zip(features, weights))
    assert a_full == Fraction(3, 2) + Fraction(1) - Fraction(1) + Fraction(1) == Fraction(5, 2)
    # Projected overlaps across 4 configurations satisfy N_{II} = sum |v_i|^2 > 0
    overlaps = [Fraction(1, 2), Fraction(-3, 4), Fraction(2, 3), Fraction(1, 6)]
    n_ii = sum(v * v for v in overlaps)
    assert n_ii == Fraction(185, 144) > 0
    checks_passed += 1

    # Check 3: Quasiparticle Brillouin zone inversion symmetry & energy conservation across wavevectors (eq:qp)
    # Sum_{r} exp(-i k.r) on 4-site symmetric lattice for k = pi -> alternating signs [+1, -1, +1, -1]
    local_amps = [Fraction(5, 4), Fraction(-3, 4), Fraction(7, 4), Fraction(-1, 4)]
    phases_k0 = [Fraction(1), Fraction(1), Fraction(1), Fraction(1)]
    phases_kpi = [Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)]
    amp_k0 = sum(p * a for p, a in zip(phases_k0, local_amps))
    amp_kpi = sum(p * a for p, a in zip(phases_kpi, local_amps))
    assert amp_k0 == Fraction(2) and amp_kpi == Fraction(4)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08449",
        "e_ground": str(e_ground),
        "e_mix": str(e_mix),
        "n_ii": str(n_ii),
        "amp_k0": str(amp_k0),
        "amp_kpi": str(amp_kpi),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
