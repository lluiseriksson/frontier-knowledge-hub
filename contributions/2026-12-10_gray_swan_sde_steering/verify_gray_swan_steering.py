"""Exact zero-float verifier for arXiv:2612.09432 (Gray-Swan SDE Steering)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:noise orthogonal ANOVA decomposition r = n + e with E[n * e] == 0 => R == N + E
    # Discrete 2-trial conditional expectation E_{p}[x_{i+1} | x_i]:
    # Conditional distribution around E_p has centered zero-mean nudges n^{(k)}: sum n^{(k)} == 0
    sigma = Fraction(2, 1)
    F_true = Fraction(3, 1)
    E_p = Fraction(7, 2)
    x_trials = [Fraction(5, 2), Fraction(9, 2)]  # exact mean is 7/2
    assert sum(x_trials) / len(x_trials) == E_p
    n_vals = [(x - E_p) / sigma for x in x_trials]
    e_val = (E_p - F_true) / sigma
    r_vals = [(x - F_true) / sigma for x in x_trials]
    assert all(r_vals[i] == n_vals[i] + e_val for i in range(len(x_trials)))
    R_mean = sum(r * r for r in r_vals) / len(r_vals)
    N_mean = sum(n * n for n in n_vals) / len(n_vals)
    E_mean = e_val * e_val
    cross = sum(n * e_val for n in n_vals) / len(n_vals)
    assert cross == 0 and R_mean == N_mean + E_mean
    checks += 1

    # Check 2: eq:om Onsager-Machlup discrete path action positivity
    D = Fraction(1, 2)
    dt = Fraction(1, 4)
    zeta = Fraction(2, 1)
    xs = [Fraction(0), Fraction(1, 2), Fraction(3, 2)]
    scores = [Fraction(1, 3), Fraction(-2, 3)]
    S_om = Fraction(1, 2) / D * sum(
        (xs[i + 1] - xs[i]) ** 2 / (2 * dt) + (dt / (2 * zeta * zeta)) * (scores[i] ** 2)
        for i in range(len(scores))
    )
    assert S_om > 0
    checks += 1

    # Check 3: eq:hakim convex steering functional J(x0) = (g * x0 - x_tgt)^2 + kappa * (x0 - x_orig)^2
    g = Fraction(3, 2)
    x_tgt = Fraction(4, 1)
    x_orig = Fraction(1, 1)
    kappa = Fraction(1, 2)
    x_star = (g * x_tgt + kappa * x_orig) / (g * g + kappa)
    def J(x0: Fraction) -> Fraction:
        return (g * x0 - x_tgt) ** 2 + kappa * ((x0 - x_orig) ** 2)
    # Exact optimality identity: J(x0) - J(x_star) == (g^2 + kappa) * (x0 - x_star)^2
    for x0 in [Fraction(0), x_orig, x_star, Fraction(3)]:
        assert J(x0) - J(x_star) == (g * g + kappa) * ((x0 - x_star) ** 2)
        assert J(x0) >= J(x_star)
    checks += 1

    payload = {
        "R_mean": str(R_mean),
        "S_om": str(S_om),
        "J_star": str(J(x_star)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
