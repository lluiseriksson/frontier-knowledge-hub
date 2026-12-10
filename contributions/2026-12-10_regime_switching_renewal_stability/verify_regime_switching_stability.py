"""Exact rational verifier for regime-switching Markov renewal stability exponents (arXiv:2612.09707)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def regime_drift_coeff(a_i: Fraction, b_i: Fraction, impulse_log_i: Fraction) -> Fraction:
    """Regime contribution a_i - (1/2) * b_i^2 + (1/lambda) * log|h_i| (th.AS.linear)."""
    return a_i - Fraction(1, 2) * b_i * b_i + impulse_log_i


def sample_lyapunov_exponent(weights: list[Fraction], regime_rates: list[Fraction]) -> Fraction:
    """Sample Lyapunov exponent Lambda = sum_{i in M} varpi_i * rate_i (eq.sample.exponent)."""
    return sum(w * r for w, r in zip(weights, regime_rates))


def kernel_row_sum(p_row: list[Fraction], psi_integrals: list[Fraction]) -> Fraction:
    """Verify Markov-renewal kernel factorization sum_j p_{ij} * integral psi_{ij} = 1 (eq.kernel.factorization)."""
    return sum(p * psi for p, psi in zip(p_row, psi_integrals))


def main() -> None:
    checks = 0

    # Check 1: Volatility-induced & switching-induced sample Lyapunov exponent Lambda < 0
    # Regime 1 is unstable locally (a_1 = +1/4, b_1 = 1/2 -> +1/8 > 0) while Regime 2 stabilizes (a_2 = -1/2, b_2 = 1 -> -1)
    varpi = [Fraction(2, 5), Fraction(3, 5)]
    assert sum(varpi) == Fraction(1)
    r1 = regime_drift_coeff(Fraction(1, 4), Fraction(1, 2), Fraction(0))  # 1/4 - 1/8 = 1/8
    r2 = regime_drift_coeff(Fraction(-1, 2), Fraction(1), Fraction(0))    # -1/2 - 1/2 = -1
    lam = sample_lyapunov_exponent(varpi, [r1, r2])
    assert r1 == Fraction(1, 8) and r2 == Fraction(-1)
    assert lam == Fraction(2, 40) - Fraction(3, 5) == Fraction(-11, 20) < Fraction(0)
    checks += 1

    # Check 2: Markov-renewal kernel factorization K_{ij} = p_{ij} * psi_{ij} & invariant stationary measure varpi = varpi * P
    p_mat = [
        [Fraction(3, 4), Fraction(1, 4)],
        [Fraction(1, 6), Fraction(5, 6)],
    ]
    # Stationary weights: varpi * P = varpi => pi_0 * (1/4) = pi_1 * (1/6) => 3*pi_0 = 2*pi_1 => (2/5, 3/5)
    assert kernel_row_sum(p_mat[0], [Fraction(1), Fraction(1)]) == Fraction(1)
    assert kernel_row_sum(p_mat[1], [Fraction(1), Fraction(1)]) == Fraction(1)
    next_varpi = [
        varpi[0] * p_mat[0][0] + varpi[1] * p_mat[1][0],
        varpi[0] * p_mat[0][1] + varpi[1] * p_mat[1][1],
    ]
    assert next_varpi == varpi
    checks += 1

    # Check 3: p-th moment polynomial decay multiplier p*(a_i + (p-1)/2 * b_i^2) vs sample exponent
    # At p = 1/2: 1/2 * (a_i - (1/4)*b_i^2), strictly smaller than pure p=2 growth!
    a_v, b_v = Fraction(1, 5), Fraction(4, 5)
    for p_mom in (Fraction(1, 2), Fraction(1), Fraction(2)):
        c_p = p_mom * (a_v + Fraction(p_mom - 1, 2) * b_v * b_v)
        # Difference c_p / p - (a_v - b_v^2/2) = (p / 2) * b_v^2 >= 0 (Jensen/moment vs sample Lyapunov gap)
        assert c_p / p_mom - (a_v - Fraction(1, 2) * b_v * b_v) == (p_mom / Fraction(2)) * b_v * b_v >= Fraction(0)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09707",
        "checks": checks,
        "lam": str(lam),
        "varpi": [str(x) for x in varpi],
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
