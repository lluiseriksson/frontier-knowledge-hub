"""Exact zero-float verifier for arXiv:2612.08454 (EventFM: Zero-Shot Forecasting of What Happens When)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def solve_3x3(mat: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction]:
    """Exact Gaussian elimination over Q."""
    a = [row[:] + [b] for row, b in zip(mat, rhs)]
    n = 3
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[piv] = a[piv], a[i]
        scale = a[i][i]
        assert scale != 0
        for j in range(i, n + 1):
            a[i][j] /= scale
        for r in range(n):
            if r != i and a[r][i] != 0:
                fac = a[r][i]
                for j in range(i, n + 1):
                    a[r][j] -= fac * a[i][j]
    return [a[i][n] for i in range(n)]


def main() -> None:
    checks_passed = 0

    # Check 1: Subcritical linear Hawkes branching matrix (prop:hawkes_containment)
    # Row sums < 1 ensure rho(Gamma) < 1 and unique stationary intensity Lambda = (I - Gamma)^{-1} mu_0
    gamma = [
        [Fraction(1, 5), Fraction(1, 4), Fraction(1, 10)],
        [Fraction(1, 6), Fraction(1, 5), Fraction(1, 4)],
        [Fraction(1, 8), Fraction(1, 8), Fraction(1, 4)],
    ]
    for row in gamma:
        assert all(x >= 0 for x in row)
        assert sum(row) < Fraction(1)
    mu0 = [Fraction(1, 2), Fraction(1), Fraction(3, 4)]
    eye_minus_g = [
        [(Fraction(1) if i == j else Fraction(0)) - gamma[i][j] for j in range(3)]
        for i in range(3)
    ]
    lam = solve_3x3(eye_minus_g, mu0)
    assert all(x > 0 for x in lam)
    for i in range(3):
        lhs = sum(eye_minus_g[i][j] * lam[j] for j in range(3))
        assert lhs == mu0[i]
    checks_passed += 1

    # Check 2: Inter-event time telescoping & direct type/quantile decoder (eq:direct_candidate_type_decoder, eq:time_quantile_decoder)
    taus = [Fraction(2), Fraction(7, 2), Fraction(6), Fraction(19, 2), Fraction(12)]
    deltas = [taus[i] - taus[i - 1] for i in range(1, len(taus))]
    assert all(d > 0 for d in deltas)
    assert sum(deltas) == taus[-1] - taus[0]
    delta_bar = (taus[-1] - taus[0]) / Fraction(len(taus) - 1)
    assert delta_bar == Fraction(5, 2)
    quantiles_k = [Fraction(1, 5), Fraction(1, 2), Fraction(9, 10)]
    q_hats = [taus[-1] + delta_bar * q for q in quantiles_k]
    assert q_hats == [Fraction(25, 2), Fraction(53, 4), Fraction(57, 4)]
    assert q_hats[0] < q_hats[1] < q_hats[2]
    # Exact normalized categorical probabilities (rational weights e_k / sum e_k)
    exp_logits = [Fraction(3), Fraction(5), Fraction(2)]
    probs = [w / sum(exp_logits) for w in exp_logits]
    assert sum(probs) == Fraction(1)
    checks_passed += 1

    # Check 3: Next-event factorization P_n(A, k) = Pr(kappa=k|H_n)*F(tau in A|k,H_n) (eq:next_event_factorization, lem:K-bijection)
    cond_times = [
        [Fraction(2, 5), Fraction(3, 5)],
        [Fraction(1, 4), Fraction(3, 4)],
        [Fraction(7, 10), Fraction(3, 10)],
    ]
    for f_k in cond_times:
        assert sum(f_k) == Fraction(1)
    joint_mass = Fraction(0)
    for p_k, f_k in zip(probs, cond_times):
        for f_ka in f_k:
            p_ak = p_k * f_ka
            assert p_ak > 0
            joint_mass += p_ak
    assert joint_mass == Fraction(1)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08454",
        "lam": [str(x) for x in lam],
        "delta_bar": str(delta_bar),
        "q_hats": [str(x) for x in q_hats],
        "joint_mass": str(joint_mass),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
