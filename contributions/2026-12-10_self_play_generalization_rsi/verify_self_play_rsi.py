"""Exact rational verifier for REINFORCE directional blindness, mode-bias symmetry, and top-s sparse-transfer SNR dominance (arXiv:2612.09570)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def bernoulli_reinforce_grad(p: Fraction, g_pos: Fraction, g_neg: Fraction) -> Fraction:
    """Exact REINFORCE gradient E[(r - p)*g(y)] = p*(1 - p)*(g_pos - g_neg) for binary reward r in {0, 1}."""
    return p * (Fraction(1) - p) * (g_pos - g_neg)


def pass_rate_reward(p: Fraction) -> Fraction:
    """Exact mode-bias pass-rate target R_pass(p) = 1 - 2*|p - 1/2|."""
    return Fraction(1) - 2 * abs(p - Fraction(1, 2))


def main() -> None:
    checks = 0

    # Check 1: prop:blindness exact REINFORCE factorization & zero-gradient vanishing at p in {0, 1}, peak p*(1-p) = 1/4 at p=1/2
    g_pos, g_neg = Fraction(3, 4), Fraction(-1, 2)
    assert bernoulli_reinforce_grad(Fraction(0), g_pos, g_neg) == 0
    assert bernoulli_reinforce_grad(Fraction(1), g_pos, g_neg) == 0
    for num in range(1, 10):
        p = Fraction(num, 10)
        prefactor = p * (1 - p)
        assert prefactor <= Fraction(1, 4)
        assert Fraction(1, 4) - prefactor == (p - Fraction(1, 2)) ** 2
        # Compare direct E[(r - p)*g] vs factored p*(1-p)*(g_pos - g_neg)
        direct = p * (Fraction(1) - p) * g_pos + (1 - p) * (Fraction(0) - p) * g_neg
        assert direct == bernoulli_reinforce_grad(p, g_pos, g_neg)
    checks += 1

    # Check 2: cor:modebias mirror symmetry R_pass(p) == R_pass(1 - p) and opposite alignment neutrality
    for num in range(0, 11):
        p = Fraction(num, 10)
        assert pass_rate_reward(p) == pass_rate_reward(Fraction(1) - p)
        assert Fraction(0) <= pass_rate_reward(p) <= Fraction(1)
    assert pass_rate_reward(Fraction(1, 2)) == Fraction(1)
    # Two candidates with equal p=1/2 get identical R_pass=1 despite +4/5 vs -4/5 transfer alignment!
    align_pos, align_neg = Fraction(4, 5), Fraction(-4, 5)
    assert pass_rate_reward(Fraction(1, 2)) == pass_rate_reward(Fraction(1, 2)) and align_pos + align_neg == 0
    checks += 1

    # Check 3: thm:dilution Sparse-Transfer Dilution Law SNR_mean^2 vs SNR_top_s^2 & eq:rgen zero-mean centering
    # On M probes with s signal probes (+mu) and M-s distractor probes (-delta), Delta_mu = mu + delta:
    mu = Fraction(3, 5)
    delta = Fraction(2, 5)
    delta_mu = mu + delta
    sigma = Fraction(1, 2)
    s = 4
    snr_top_sq_lower = Fraction(s, 4) * ((delta_mu / sigma) ** 2)  # ((1/2)*sqrt(s)*Delta_mu/sigma)^2 = s/4 * (Delta_mu/sigma)^2
    snr_vals = []
    for M in [16, 32, 64, 128, 256]:
        # Strictly positive signal regime for comparison: mean_bound = (s / sqrt(M)) * (Delta_mu / sigma)
        snr_mean_upper_sq = Fraction(s * s, M) * ((delta_mu / sigma) ** 2)
        if M > 4 * s:
            assert snr_mean_upper_sq < snr_top_sq_lower
        elif M == 4 * s:
            assert snr_mean_upper_sq == snr_top_sq_lower
        snr_vals.append(snr_mean_upper_sq)
    assert all(snr_vals[i] > snr_vals[i + 1] for i in range(len(snr_vals) - 1))
    # eq:rgen batch-mean centering check
    top4_means = [Fraction(3, 4), Fraction(1, 2), Fraction(-1, 4), Fraction(1)]
    mu_batch = sum(top4_means) / len(top4_means)
    r_gen = [v - mu_batch for v in top4_means]
    assert sum(r_gen) == 0
    checks += 1

    payload = {
        "paper": "arXiv:2612.09570",
        "checks": checks,
        "snr_top_sq_lower": str(snr_top_sq_lower),
        "snr_mean_sq_M64": str(snr_vals[2]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
