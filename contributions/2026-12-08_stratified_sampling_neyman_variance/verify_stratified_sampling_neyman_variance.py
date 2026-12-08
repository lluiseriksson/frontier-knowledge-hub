"""Zero-float exact rational verification for arXiv:2612.11531 (Stratified Sampling)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def strat_var(N_h: list[int], n_h: list[int], S_sq: list[Fraction]) -> Fraction:
    N = sum(N_h)
    tot = Fraction(0)
    for Nh, nh, s2 in zip(N_h, n_h, S_sq):
        assert 1 <= nh <= Nh
        W = Fraction(Nh, N)
        fpc = Fraction(1) - Fraction(nh, Nh)
        tot += (W ** 2) * fpc * (s2 / nh)
    return tot


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    N_h = [100, 200, 150]
    S_h = [Fraction(2), Fraction(3), Fraction(4)]  # rational S_h -> S_sq = [4, 9, 16]
    S_sq = [s * s for s in S_h]
    N = sum(N_h)

    # 1. Exact census zeroing n_h = N_h => Var == 0
    assert strat_var(N_h, N_h, S_sq) == 0
    checks += 1

    # 2. Monotonicity as n_h grows
    allocs = [[10, 20, 15], [20, 40, 30], [40, 80, 60]]
    vars_list = [strat_var(N_h, n_list, S_sq) for n_list in allocs]
    assert vars_list[0] > vars_list[1] > vars_list[2] > 0
    checks += 1

    # 3. Exact Cauchy-Schwarz Neyman lower bound vs proportional & Neyman allocations for sum n_h = 90
    # Here N_h * S_h = [200, 600, 600], sum = 1400. Proportional n_h = [20, 40, 30].
    # Exact Neyman integer match: total n = 140 -> n_neyman = [20, 60, 60]!
    n_tot = 140
    n_neyman = [20, 60, 60]
    n_prop = [31, 62, 47]  # sum = 140
    assert sum(n_neyman) == sum(n_prop) == n_tot
    v_ney = strat_var(N_h, n_neyman, S_sq)
    v_prop = strat_var(N_h, n_prop, S_sq)
    assert 0 < v_ney < v_prop
    # Exact lower bound without FPC: (sum W_h S_h)^2 / n_tot - sum (N_h/N^2) S_h^2
    ws_sum = sum(Fraction(Nh, N) * s for Nh, s in zip(N_h, S_h))
    exact_lb = (ws_sum ** 2) / n_tot - sum(Fraction(Nh, N * N) * s2 for Nh, s2 in zip(N_h, S_sq))
    assert v_ney == exact_lb
    checks += 3

    certs.append({"v_ney": str(v_ney), "v_prop": str(v_prop), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
