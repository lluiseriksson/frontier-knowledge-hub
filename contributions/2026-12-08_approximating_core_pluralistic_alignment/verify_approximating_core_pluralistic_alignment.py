#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.10875 (Approximating the Core & Alignment)."""

from fractions import Fraction
import hashlib


def check_proportional_fairness_exact_core():
    checks = 0
    # Separable linear utility matrices U[i][j] on simplex x in Delta_m
    # Check Proportional Fairness (1-Core) condition: sum_i u_i(y)/u_i(x*) <= n implies no coalition S deviates with factor n/|S|
    cases = [
        # Symmetric orthogonal block alignment utilities: U = I_m => uniform x* = (1/m, ..., 1/m)
        ([[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)],
         [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]),
        # Balanced 4-agent 2-issue public goods with known proportional-fair optimum x* = (1/2, 1/2)
        ([[Fraction(2), Fraction(1)], [Fraction(2), Fraction(1)], [Fraction(1), Fraction(2)], [Fraction(1), Fraction(2)]],
         [Fraction(1, 2), Fraction(1, 2)]),
    ]
    for U, x_star in cases:
        n = len(U)
        m = len(U[0])
        assert sum(x_star) == 1 and all(x >= 0 for x in x_star)
        u_star = [sum(U[i][j] * x_star[j] for j in range(m)) for i in range(n)]
        assert all(u > 0 for u in u_star)
        # Test arbitrary simplex deviations y in Delta_m
        dev_grid = []
        if m == 2:
            dev_grid = [[Fraction(k, 8), Fraction(8 - k, 8)] for k in range(9)]
        else:
            dev_grid = [[Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)], [Fraction(1), Fraction(0), Fraction(0)],
                        [Fraction(1, 2), Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(1, 4), Fraction(3, 4)]]
        for y in dev_grid:
            assert sum(y) == 1
            u_y = [sum(U[i][j] * y[j] for j in range(m)) for i in range(n)]
            pf_sum = sum(u_y[i] / u_star[i] for i in range(n))
            assert pf_sum <= n
            # Therefore, no coalition S can achieve strictly > (n/|S|)*u_star for all i in S on budget |S|/n * 1
            for mask in range(1, 1 << n):
                S = [i for i in range(n) if (mask >> i) & 1]
                # Coalition scaled allocation y_S = (|S|/n) * y vs x_star
                u_coal = [Fraction(len(S), n) * u_y[i] for i in S]
                # Sum of ratios u_coal[i]/u_star[i] = (|S|/n) * sum_{i in S} u_y[i]/u_star[i] <= |S| * pf_sum / n <= |S|
                assert sum(u_coal[idx] / u_star[i] for idx, i in enumerate(S)) <= len(S)
                assert not all(u_coal[idx] > u_star[i] for idx, i in enumerate(S))
                checks += 1
    return checks


def check_incremental_nash_parameters():
    checks = 0
    # Verify exact algebraic identities for eta = 1/(16n), h = (1 - eta)/n, threshold = eta/(2m), zeta, E
    # Plus rational brackets on e/(e-1): 15819/10000 < e/(e-1) < 15820/10000 via partial Taylor bounds of exp(1)
    # Sum_{k=0}^{8} 1/k! < e < Sum_{k=0}^{8} 1/k! + 1/(8*8!)
    e_lo = sum(Fraction(1, fact) for fact in [1, 1, 2, 6, 24, 120, 720, 5040, 40320])
    e_hi = e_lo + Fraction(1, 8 * 40320)
    alpha_lo = e_hi / (e_hi - 1)  # x/(x-1) decreases for x > 1
    alpha_hi = e_lo / (e_lo - 1)
    assert Fraction(15819, 10000) < alpha_lo < alpha_hi < Fraction(15820, 10000)
    checks += 1

    for n in range(1, 12):
        eta = Fraction(1, 16 * n)
        h = (1 - eta) / n
        assert 0 < eta < Fraction(1, 2)
        assert n * h + eta == 1
        for m in range(1, 8):
            gap_lb = eta / (2 * m)
            zeta = (eta * eta) / (2 * m * n)
            E = (eta * eta * zeta * zeta) / (8 * n * n)
            assert 0 < E < zeta < gap_lb < h
            checks += 1
    return checks


def main():
    c1 = check_proportional_fairness_exact_core()
    c2 = check_incremental_nash_parameters()
    total = c1 + c2
    payload = f"2612.10875|c1={c1}|c2={c2}|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
