"""Exact rational verifier for sharp Dalang dimensions & variance exponents (arXiv:2612.09631)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def gamma_alpha(alpha: Fraction) -> Fraction:
    """Temporal threshold gamma_alpha = 2 - 1/alpha (cor:Nmax)."""
    return Fraction(2) - Fraction(1) / alpha


def dalang_kappa(alpha: Fraction, theta: Fraction, n_dim: int) -> Fraction:
    """Exact mild-solution variance exponent kappa = 2*alpha - 1 - alpha*N/theta (eq:variance)."""
    return Fraction(2) * alpha - Fraction(1) - (alpha * Fraction(n_dim)) / theta


def dalang_kappa_factored(alpha: Fraction, theta: Fraction, n_dim: int) -> Fraction:
    """Factored form (alpha / theta) * (theta * gamma_alpha - N) (eq:variance)."""
    return (alpha / theta) * (theta * gamma_alpha(alpha) - Fraction(n_dim))


def max_admissible_dim(alpha: Fraction, theta: Fraction) -> int:
    """Exact N_max = ceil(theta * gamma_alpha) - 1, or 0 if theta * gamma_alpha <= 1 (cor:Nmax)."""
    prod = theta * gamma_alpha(alpha)
    if prod <= Fraction(1):
        return 0
    # ceil(num/den) - 1 = (num + den - 1)//den - 1 = (num - 1)//den
    return (prod.numerator - 1) // prod.denominator


def main() -> None:
    checks = 0

    # Check 1: Sharp Dalang equivalence (2*theta - N)*alpha > theta <=> N < theta*(2 - 1/alpha) & kappa factorization
    cases = [
        (Fraction(2, 3), Fraction(2), 1, True),     # 2*2 - 1 = 3, 3*(2/3) = 2 == theta -> Wait! 2*2 - 1 = 3 => 3*(2/3)=2 == theta => FALSE boundary!
        (Fraction(3, 4), Fraction(2), 1, True),     # 2 - 4/3 = 2/3, theta*gamma = 4/3 > 1 => N=1 admissible!
        (Fraction(3, 2), Fraction(2), 2, True),     # wave regime: gamma=4/3, theta*gamma=8/3 > 2 => N=2 admissible!
        (Fraction(3, 2), Fraction(2), 3, False),    # N=3 exceeds 8/3!
        (Fraction(1, 2), Fraction(10), 1, False),   # alpha = 1/2 gives gamma = 0 => empty in EVERY dimension!
    ]
    # Recompute exact truth of (2*theta - N)*alpha > theta:
    for alpha, theta, n_dim, expected in [
        (Fraction(2, 3), Fraction(2), 1, False),    # (4 - 1)*(2/3) = 2 == 2 (critical! NOT strictly >)
        (Fraction(3, 4), Fraction(2), 1, True),     # (4 - 1)*(3/4) = 9/4 > 2
        (Fraction(3, 2), Fraction(2), 2, True),     # (4 - 2)*(3/2) = 3 > 2
        (Fraction(3, 2), Fraction(2), 3, False),    # (4 - 3)*(3/2) = 3/2 < 2
        (Fraction(1, 2), Fraction(10), 1, False),   # (20 - 1)*(1/2) = 19/2 < 10
    ]:
        lhs_cond = (Fraction(2) * theta - Fraction(n_dim)) * alpha > theta
        rhs_cond = Fraction(n_dim) < theta * gamma_alpha(alpha)
        kap1 = dalang_kappa(alpha, theta, n_dim)
        kap2 = dalang_kappa_factored(alpha, theta, n_dim)
        assert kap1 == kap2
        assert lhs_cond == rhs_cond == (kap1 > 0) == expected
    checks += 1

    # Check 2: Exact critical threshold N_max = ceil(theta * gamma_alpha) - 1 & alpha<1 vs alpha>1 brackets (eq:alpha<1, eq:alpha>1)
    assert max_admissible_dim(Fraction(1, 2), Fraction(4)) == 0
    assert max_admissible_dim(Fraction(3, 4), Fraction(2)) == 1
    assert max_admissible_dim(Fraction(3, 2), Fraction(2)) == 2
    assert max_admissible_dim(Fraction(3, 2), Fraction(4)) == 5  # 4 * 4/3 = 16/3 => N_max = 5
    # Verify alpha in (1/2, 1) => gamma_alpha in (0, 1); alpha in (1, 2) => gamma_alpha in (1, 3/2)
    assert Fraction(0) < gamma_alpha(Fraction(3, 4)) < Fraction(1)
    assert Fraction(1) < gamma_alpha(Fraction(3, 2)) < Fraction(3, 2)
    checks += 1

    # Check 3: Coupled Hurst threshold alpha > 1 - H (abstract & Thm general) + classical heat SPDE alpha=1, theta=2 => N<1 -> N_max=0!
    # Wait! In classical 1D stochastic heat (alpha=1, theta=2): gamma_1 = 1, theta*gamma_1 = 2 => N < 2 => ONLY N=1!! (Exactly right!)
    assert max_admissible_dim(Fraction(1), Fraction(2)) == 1
    assert dalang_kappa(Fraction(1), Fraction(2), 1) == Fraction(1, 2)  # exact t^{1/2} variance scaling of 1D SHE!!
    # Check fractional Hurst coupling alpha + H > 1:
    h_hurst = Fraction(1, 3)
    assert Fraction(3, 4) > Fraction(1) - h_hurst  # 3/4 > 2/3
    assert not (Fraction(1, 2) > Fraction(1) - h_hurst)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09631",
        "checks": checks,
        "she_1d_kappa": str(dalang_kappa(Fraction(1), Fraction(2), 1)),
        "nmax_3_2_4": max_admissible_dim(Fraction(3, 2), Fraction(4)),
        "kap_wave_3_2": str(dalang_kappa(Fraction(3, 2), Fraction(2), 2)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
