"""Exact zero-float verifier for arXiv:2612.06462 (Lossy Preemption Scheduling)."""
import hashlib
import json
import math
from fractions import Fraction


def alpha_closed_form(k: int, gamma: Fraction) -> Fraction:
    assert Fraction(0) <= gamma <= Fraction(1)
    if gamma == Fraction(1):
        return Fraction(k + 1)
    one_minus_g = Fraction(1) - gamma
    return ((Fraction(2) - gamma) ** (k + 1) - Fraction(1)) / one_minus_g


def alpha_binomial_integral(k: int, gamma: Fraction) -> Fraction:
    """Exact integral (k+1) * int_0^1 (1 + (1-gamma)*xi)^k dxi."""
    one_minus_g = Fraction(1) - gamma
    total = Fraction(0)
    for j in range(k + 1):
        total += math.comb(k, j) * (one_minus_g ** j) * Fraction(k + 1, j + 1)
    return total


def main() -> None:
    checks: dict[str, object] = {}

    # 1. Exact agreement between binomial integral and closed form across k=1..6 and rational gamma
    gammas = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    table = {}
    for k in range(1, 7):
        row = {}
        prev_val = None
        for g in gammas:
            a_cf = alpha_closed_form(k, g)
            a_int = alpha_binomial_integral(k, g)
            assert a_cf == a_int
            if g < Fraction(1):
                assert (Fraction(1) - g) * a_cf == (Fraction(2) - g) ** (k + 1) - 1
            if k == 1:
                assert a_cf == Fraction(3) - g
            # Monotonically decreasing in recall factor gamma
            if prev_val is not None:
                assert a_cf < prev_val
            prev_val = a_cf
            # Always satisfies (2 - g)^k <= alpha
            assert a_cf >= (Fraction(2) - g) ** k
            row[str(g)] = str(a_cf)
        if k in (1, 2, 3):
            table[str(k)] = row
    checks["alpha_values"] = table

    # 2. Exact deterministic b-scaling optimization for 1 - gamma = q^2 in Q^2:
    # Optimal b = 1 + q gives b(b - gamma)/(b - 1) == 2 - gamma + 2q
    b_opt_checks = {}
    for q in (Fraction(1, 2), Fraction(1, 3), Fraction(2, 5), Fraction(1)):
        gamma = Fraction(1) - q * q
        b = Fraction(1) + q
        ratio_factor = (b * (b - gamma)) / (b - Fraction(1))
        expected = Fraction(2) - gamma + 2 * q
        assert ratio_factor == expected
        # Check suboptimal perturbed b' > expected
        b2 = Fraction(1) + Fraction(3, 2) * q
        assert (b2 * (b2 - gamma)) / (b2 - Fraction(1)) > expected
        b_opt_checks[str(gamma)] = str(expected)
    checks["b_scaling_opt"] = b_opt_checks

    # 3. Finite SPT completion-time check for kill-and-restart (gamma=0) adversary interruption
    # 3 jobs interrupted after spending B_j = 1 each (total B = 3), p_j = 1 -> opt finishes at 1,2,3 (sum 6, k=1 -> 6)
    # Wait: after interruption alg must rerun full p_j=1 each from t>=3 -> completions 4, 5, 6 (sum 15); 15/6 = 2.5
    p = [Fraction(1), Fraction(1), Fraction(1)]
    opt_c = [sum(p[: j + 1]) for j in range(3)]
    B = sum(p)
    alg_lb = [B + (Fraction(1) - Fraction(0)) * c for c in opt_c]
    assert sum(alg_lb) == Fraction(15) and sum(opt_c) == Fraction(6)
    checks["discrete_k1_gamma0_lb"] = str(sum(alg_lb) / sum(opt_c))

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
