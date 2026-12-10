"""Exact rational verifier for LLM watermark MAP majority decoding & effective sample size (arXiv:2612.09627)."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def effective_sample_size(weights: list[Fraction]) -> Fraction:
    """Exact N_k = (sum_t g_t)^2 / sum_t g_t^2 (eq:neff)."""
    s1 = sum(weights)
    s2 = sum(w * w for w in weights)
    assert s2 > 0
    return (s1 * s1) / s2


def binomial_posterior_ratio(eta: Fraction, n: int, k_match: int) -> Fraction:
    """Exact likelihood ratio Pr(votes | m=1) / Pr(votes | m=0) under uniform prior (lem:majority)."""
    p_hit = Fraction(1, 2) + eta
    p_miss = Fraction(1, 2) - eta
    assert Fraction(0) < eta < Fraction(1, 2)
    num = (p_hit ** k_match) * (p_miss ** (n - k_match))
    den = (p_miss ** k_match) * (p_hit ** (n - k_match))
    return num / den


def main() -> None:
    checks = 0

    # Check 1: Single-key MAP optimality of majority vote eq:majority across n=5, eta=1/6
    # Sum y_t = k_match - (n - k_match) = 2*k_match - n; likelihood ratio == ((1 + 2*eta)/(1 - 2*eta))^{2*k_match - n}
    eta = Fraction(1, 6)
    ratio_base = (Fraction(1) + Fraction(2) * eta) / (Fraction(1) - Fraction(2) * eta)  # (4/3)/(2/3) = 2
    assert ratio_base == Fraction(2)
    for k_match in range(6):
        sum_y = 2 * k_match - 5
        lr = binomial_posterior_ratio(eta, 5, k_match)
        expected_lr = (ratio_base ** sum_y) if sum_y >= 0 else Fraction(1) / (ratio_base ** (-sum_y))
        assert lr == expected_lr
        # Majority vote recovers m=1 iff sum_y > 0 iff LR > 1!
        assert (lr > Fraction(1)) == (sum_y > 0)
    # Exact bit error probability xi_5 = Pr(k <= 2) for p = 1/2 + 1/6 = 2/3
    p_hit = Fraction(1, 2) + eta
    xi_5 = sum(
        Fraction(math.comb(5, k)) * (p_hit ** k) * ((Fraction(1) - p_hit) ** (5 - k))
        for k in range(3)
    )
    assert xi_5 == Fraction(51, 243) == Fraction(17, 81)
    checks += 1

    # Check 2: Effective sample size Cauchy-Schwarz bound N_k <= n with equality iff uniform weights (eq:neff)
    w_nonunif = [Fraction(1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    n_eff_nonunif = effective_sample_size(w_nonunif)
    # sum = 2, sum sq = 1 + 1/4 + 1/16 + 1/16 = 11/8 => N_eff = 4 / (11/8) = 32/11 < 4!
    assert n_eff_nonunif == Fraction(32, 11) < Fraction(len(w_nonunif))
    w_unif = [Fraction(3, 5)] * 4
    assert effective_sample_size(w_unif) == Fraction(4)
    # Compare Hoeffding exponent 2 * eta^2 * N_k:
    hoeff_exp = Fraction(2) * eta * eta * n_eff_nonunif
    assert hoeff_exp == Fraction(16, 99)
    checks += 1

    # Check 3: Multi-key token likelihood factorization (eq:token-lik) 2^{-KL} prod_i (1 + 2*eta_j * y_{t,j,i} * m~)
    # Verify exact equality against unfactored product prod_k prod_i (1/2 + eta_k * I{j=k} * y_{t,k,i} * m~) for K=2, L=3, j=0
    k_keys, l_bits = 2, 3
    etas = [Fraction(1, 5), Fraction(1, 8)]
    y_mat = [[1, -1, 1], [1, 1, -1]]
    m_tilde = [[1, 1, -1], [-1, 1, 1]]
    j_active = 0
    lhs_lik = Fraction(1)
    for k in range(k_keys):
        for i in range(l_bits):
            ind = 1 if k == j_active else 0
            lhs_lik *= Fraction(1, 2) + etas[k] * ind * y_mat[k][i] * m_tilde[k][i]
    rhs_lik = Fraction(1, 1 << (k_keys * l_bits))
    for i in range(l_bits):
        rhs_lik *= Fraction(1) + Fraction(2) * etas[j_active] * y_mat[j_active][i] * m_tilde[j_active][i]
    assert lhs_lik == rhs_lik
    checks += 1

    payload = {
        "paper": "arXiv:2612.09627",
        "checks": checks,
        "xi_5": str(xi_5),
        "n_eff_nonunif": str(n_eff_nonunif),
        "rhs_lik": str(rhs_lik),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
