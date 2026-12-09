"""Exact-Q verifier for arXiv:2612.10430 (Mahalanobis Margin Bound & Task Confusion Attenuation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_pooled_covariance_mahalanobis_symmetry() -> dict:
    # From eq:gamma-intro & eq:gamma: pooled precision ((Sigma_i + Sigma_j)/2)^{-1} is symmetric => gamma_ij == gamma_ji >= 0
    mu_i = [Fraction(2), Fraction(-1, 2)]
    mu_j = [Fraction(-1), Fraction(1)]
    sig_i = [Fraction(3, 2), Fraction(1, 2)]   # diagonal cov entries
    sig_j = [Fraction(1, 2), Fraction(3, 2)]
    sig_avg = [Fraction(sig_i[k] + sig_j[k], 2) for k in range(2)]
    assert sig_avg == [Fraction(1), Fraction(1)]
    gamma_ij = sum(Fraction((mu_i[k] - mu_j[k]) ** 2, sig_avg[k]) for k in range(2))
    gamma_ji = sum(Fraction((mu_j[k] - mu_i[k]) ** 2, sig_avg[k]) for k in range(2))
    assert gamma_ij == gamma_ji == Fraction(45, 4) > 0
    return {"gamma_ij": str(gamma_ij)}


def check_task_pair_prefactor_nonneg() -> dict:
    # From eq:headline-intro: prefactor M * C^2 * T * (T - 1) / (N - 1) >= 0 (vanishes for T == 1, strictly > 0 for T >= 2)
    M, C, N = Fraction(2), 5, 100
    vals = {}
    for T in [1, 2, 4]:
        pref = Fraction(M * C * C * T * (T - 1), N - 1)
        assert pref >= 0
        vals[str(T)] = str(pref)
    assert vals["1"] == "0" and Fraction(vals["4"]) > Fraction(vals["2"]) > 0
    return vals


def check_condition_number_relaxed_exponent() -> dict:
    # From eq:offdiag vs eq:relaxed-bound: (1 - nu)/(8 kappa) >= 1/(16 kappa_max) whenever nu <= 1/2 and kappa <= kappa_max
    nu = Fraction(1, 3)
    kappa = Fraction(2)
    kappa_max = Fraction(3)
    lhs = Fraction(1 - nu, 8 * kappa)
    rhs = Fraction(1, 16 * kappa_max)
    assert lhs == Fraction(1, 24) >= rhs == Fraction(1, 48) > 0
    return {"lhs_coeff": str(lhs), "rhs_coeff": str(rhs)}


def main() -> None:
    c1 = check_pooled_covariance_mahalanobis_symmetry()
    c2 = check_task_pair_prefactor_nonneg()
    c3 = check_condition_number_relaxed_exponent()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
