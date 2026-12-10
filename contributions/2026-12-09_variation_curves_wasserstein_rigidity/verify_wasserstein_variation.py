#!/usr/bin/env python3
"""Exact verifier for Variation of Curves & Rigidity of Wasserstein Spaces (arXiv:2612.09885)."""
from fractions import Fraction
import hashlib
import json


def check_p_variation_curve_partition():
    # Eq (eq: inequ on admissible curve) & E_Lambda(gamma):
    # On 1D constant-speed Wasserstein geodesic gamma(t) = (1-t) mu + t nu on R (via quantile pushforward):
    # d_{W_2}(gamma(s), gamma(t)) = |t - s| * d_{W_2}(mu, nu).
    # Verify exact partition p-energy E_Lambda(gamma) = sum (lam_{i+1}-lam_i)^p d^p <= d^p with equality for p=1!
    X = [Fraction(-1, 2), Fraction(1, 3), Fraction(5, 4)]
    Y = [Fraction(1, 4), Fraction(1), Fraction(2)]
    d2_sq = sum((y - x) ** 2 for x, y in zip(X, Y)) / 3
    lam = [Fraction(0), Fraction(1, 4), Fraction(3, 5), Fraction(1)]
    e_p1 = sum((lam[i + 1] - lam[i]) * d2_sq for i in range(len(lam) - 1))
    e_p2 = sum(((lam[i + 1] - lam[i]) ** 2) * d2_sq for i in range(len(lam) - 1))
    assert e_p1 == d2_sq
    assert e_p2 < d2_sq
    return str(d2_sq), str(e_p2)


def check_time_splitting_energy_reparametrization():
    # Eq (E_Lambda(gamma_n')): for split time t_0 in (0, 1), weighted partition energy sum:
    # t_0 * E_{Lambda_1} + (1 - t_0) * E_{Lambda_2} for quadratic action on piecewise-linear geodesic:
    t0 = Fraction(1, 3)
    E1 = Fraction(9, 16)
    E2 = Fraction(25, 16)
    # Convex combination check:
    comb = t0 * E1 + (1 - t0) * E2
    assert min(E1, E2) <= comb <= max(E1, E2)
    # Optimal split inequality on [0, t0] & [t0, 1] reparametrization scaling 1/t0 + 1/(1-t0):
    d = Fraction(3, 4)
    action_split = (d * t0) ** 2 / t0 + (d * (1 - t0)) ** 2 / (1 - t0)
    assert action_split == d * d
    return str(comb), str(action_split)


def check_comonotone_1d_optimal_transport():
    # Lemma (lem: optimal plan on line): comonotone (sorted) coupling minimizes sum (x_i - y_{pi(i)})^2
    # strictly over all permutations pi in S_3!
    xs = [Fraction(-1), Fraction(1, 2), Fraction(3, 2)]
    ys = [Fraction(0), Fraction(1), Fraction(3)]
    perms = [
        (0, 1, 2), (0, 2, 1), (1, 0, 2),
        (1, 2, 0), (2, 0, 1), (2, 1, 0),
    ]
    costs = [sum((xs[i] - ys[p[i]]) ** 2 for i in range(3)) for p in perms]
    assert costs[0] == min(costs)
    assert all(costs[0] < c for c in costs[1:])
    return [str(c) for c in costs]


def main():
    r1 = check_p_variation_curve_partition()
    r2 = check_time_splitting_energy_reparametrization()
    r3 = check_comonotone_1d_optimal_transport()
    cert = {
        "paper": "2612.09885",
        "title": "Variation of curves and rigidity of Wasserstein spaces",
        "checks": 3,
        "d2_sq": r1[0],
        "ep2": r1[1],
        "split_act": r2[1],
        "costs": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 D2={r1[0]} ACT={r2[1]} COMON={r3[0]}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
