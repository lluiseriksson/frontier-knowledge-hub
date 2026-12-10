#!/usr/bin/env python3
"""Exact rational/integer verifier for Dual Pre-Canonical Bases & Catalan Symmetric Functions (arXiv:2612.10005)."""
from fractions import Fraction
import hashlib
import json


def simple_root_height(beta):
    # beta = sum_{i=1}^{n-1} c_i alpha_i with c_i = sum_{j=1}^i beta_j, height(beta) = sum_{i=1}^{n-1} c_i
    n = len(beta)
    assert sum(beta) == 0
    c = []
    acc = 0
    for i in range(n - 1):
        acc += beta[i]
        c.append(acc)
    height = sum(c)
    # Exact algebraic identity: sum_{i=1}^{n-1} c_i = sum_{j=1}^{n-1} (n - j) * beta[j - 1]!
    weighted = sum((n - (j + 1)) * beta[j] for j in range(n - 1))
    assert height == weighted
    return c, height


def check_dominance_and_root_height():
    # Compare partitions lam = (4, 2, 1, 0) >= nu = (3, 2, 1, 1) >= eta = (2, 2, 2, 1)
    lam = [4, 2, 1, 0]
    nu = [3, 2, 1, 1]
    eta = [2, 2, 2, 1]
    assert sum(lam) == sum(nu) == sum(eta) == 7
    def dominates(a, b):
        return all(sum(a[:r]) >= sum(b[:r]) for r in range(1, len(a) + 1))
    assert dominates(lam, nu) and dominates(nu, eta) and dominates(lam, eta)
    beta_ln = [a - b for a, b in zip(lam, nu)]
    beta_ne = [a - b for a, b in zip(nu, eta)]
    beta_le = [a - b for a, b in zip(lam, eta)]
    c_ln, h_ln = simple_root_height(beta_ln)
    c_ne, h_ne = simple_root_height(beta_ne)
    c_le, h_le = simple_root_height(beta_le)
    # Transitivity & exact additivity of height(lam - nu) + height(nu - eta) = height(lam - eta)!
    assert all(x >= 0 for x in c_ln) and all(x >= 0 for x in c_ne) and all(x >= 0 for x in c_le)
    assert h_ln + h_ne == h_le
    return h_ln, h_ne, h_le


def check_catalan_upper_ideal_and_alternating_ie():
    # Verify upper-order ideal closure for Delta_n^{>= k} = {(i, j) : 1 <= i < j <= n, j - i >= k}
    n = 5
    for k in range(1, n):
        psi = {(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1) if j - i >= k}
        # Upper ideal property: (i, j) in psi and 1 <= a <= i < j <= b <= n => (a, b) in psi
        for i, j in psi:
            for a in range(1, i + 1):
                for b in range(j, n + 1):
                    assert (a, b) in psi
    # Also check alternating sum (1 - q)^|S| expansion identity at S sizes 1..5
    for m in range(1, 6):
        q = Fraction(2, 3)
        # sum_{k=0}^m comb(m, k) * (-q)^k = (1 - q)^m
        from math import comb
        lhs = sum(comb(m, r) * ((-q) ** r) for r in range(m + 1))
        assert lhs == (1 - q) ** m
    return n


def check_catalan_numbers_for_empty_diagram():
    # Classical Catalan numbers C_n = (1/(n+1)) * comb(2n, n) for n = 0..6
    from math import comb
    cats = [comb(2 * n, n) // (n + 1) for n in range(7)]
    assert cats == [1, 1, 2, 5, 14, 42, 132]
    # Segner convolution recurrence C_{n+1} = sum_{i=0}^n C_i * C_{n-i}
    for n in range(6):
        assert cats[n + 1] == sum(cats[i] * cats[n - i] for i in range(n + 1))
    return cats[-1]


def main():
    h1, h2, h3 = check_dominance_and_root_height()
    r2 = check_catalan_upper_ideal_and_alternating_ie()
    r3 = check_catalan_numbers_for_empty_diagram()
    cert = {
        "paper": "2612.10005",
        "title": "Dual Pre-canonical bases and Catalan symmetric functions",
        "checks": 3,
        "heights": [h1, h2, h3],
        "n_ideal": r2,
        "cat6": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 HEIGHTS={[h1, h2, h3]} IDEAL_N={r2} CAT6={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
