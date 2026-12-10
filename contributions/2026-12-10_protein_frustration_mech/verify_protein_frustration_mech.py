"""Exact zero-float verifier for arXiv:2612.09026 (Protein Frustration & GNM Mechanics)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def gnm_energy(gamma: Fraction, edges: list[tuple[int, int]], x: list[Fraction]) -> Fraction:
    return (gamma / Fraction(2)) * sum(((x[i] - x[j]) ** 2 for i, j in edges), Fraction(0))


def kirchhoff_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[Fraction]]:
    mat = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i, j in edges:
        mat[i][i] += Fraction(1)
        mat[j][j] += Fraction(1)
        mat[i][j] -= Fraction(1)
        mat[j][i] -= Fraction(1)
    return mat


def main() -> None:
    checks_passed = 0

    # Check 1: Kirchhoff Laplacian quadratic form identity H(x) = (gamma/2)*x^T Gamma x & rigid mode Gamma*1 == 0 (eq:gnm_cov)
    n_res = 4
    edges_rc = [(0, 1), (1, 2), (2, 3), (0, 2)]
    gamma = Fraction(3)
    x = [Fraction(1, 2), Fraction(-1), Fraction(3, 2), Fraction(2)]
    mat_rc = kirchhoff_matrix(n_res, edges_rc)
    quad_form = sum(x[i] * mat_rc[i][j] * x[j] for i in range(n_res) for j in range(n_res))
    assert (gamma / Fraction(2)) * quad_form == gnm_energy(gamma, edges_rc, x)
    # All-ones translation mode annihilated
    ones = [Fraction(1)] * n_res
    assert [sum(mat_rc[i][j] * ones[j] for j in range(n_res)) for i in range(n_res)] == [Fraction(0)] * n_res
    assert gnm_energy(gamma, edges_rc, ones) == Fraction(0)
    checks_passed += 1

    # Check 2: Cutoff extension r_c -> r_c + delta Loewner monotonicity u^T Gamma(r_c) u <= u^T Gamma_0 u (eq:extended, eq:energy_bound)
    edges_ext = edges_rc + [(0, 3), (1, 3)]
    e_base = gnm_energy(gamma, edges_rc, x)
    e_ext = gnm_energy(gamma, edges_ext, x)
    e_delta = gnm_energy(gamma, [(0, 3), (1, 3)], x)
    assert e_ext - e_base == e_delta >= Fraction(0)
    assert e_base <= e_ext
    checks_passed += 1

    # Check 3: ESM evolutionary frustration score exact 19-vs-20 leave-one-out mean relation (eq:esm)
    # F_i^ESM = E_i(s_i) - (1/19)*sum_{a!=s_i} E_i(a) = (1/19)*sum_{a!=s_i} (z(a) - z(s_i)) = (20/19)*(mean(z) - z(s_i))
    logits = [Fraction(i, 4) for i in range(20)]
    s_idx = 5
    f_esm = Fraction(1, 19) * sum(logits[a] - logits[s_idx] for a in range(20) if a != s_idx)
    mean_z = sum(logits, Fraction(0)) / Fraction(20)
    assert f_esm == Fraction(20, 19) * (mean_z - logits[s_idx])
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09026",
        "checks": checks_passed,
        "e_base": str(e_base),
        "f_esm": str(f_esm),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
