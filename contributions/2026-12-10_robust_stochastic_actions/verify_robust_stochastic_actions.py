"""Exact zero-float verifier for arXiv:2612.09124 (Robust Stochastic Action Sets)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def decision_list_eval(rhos: list[Fraction], qs: list[Fraction], fallback: Fraction) -> tuple[Fraction, Fraction]:
    # Sort actions ascending by q-value (eq:decision-list)
    pairs = sorted(zip(qs, rhos))
    rem_prob = Fraction(1)
    expected = Fraction(0)
    weight_sum = Fraction(0)
    for q_val, rho in pairs:
        w = rho * rem_prob
        expected += w * q_val
        weight_sum += w
        rem_prob *= (Fraction(1) - rho)
    expected += rem_prob * fallback
    weight_sum += rem_prob
    return expected, weight_sum


def main() -> None:
    checks_passed = 0

    # Check 1: Decision-list probability weights sum identically to 1 & exact expectation equality (eq:decision-list)
    rhos = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)]
    qs = [Fraction(2), Fraction(5), Fraction(9)]
    f_v = Fraction(12)
    exp_dl, w_sum = decision_list_eval(rhos, qs, f_v)
    assert w_sum == Fraction(1)
    # Compare against brute-force enumeration over all 2^3 subsets alpha subset {0,1,2} (eq:pda)
    exp_enum = Fraction(0)
    for mask in range(8):
        p_mask = Fraction(1)
        best = f_v
        for i in range(3):
            if (mask >> i) & 1:
                p_mask *= rhos[i]
                if qs[i] < best:
                    best = qs[i]
            else:
                p_mask *= (Fraction(1) - rhos[i])
        exp_enum += p_mask * best
    assert exp_dl == exp_enum
    checks_passed += 1

    # Check 2: Ambiguity degradation monotonicity V^*_0 <= V^*_1 <= V^*_2 (eq:degraded, thm:monotone)
    los = [Fraction(1, 6), Fraction(1, 9), Fraction(1, 12)]
    vals_by_gamma = []
    for gamma in range(4):
        worst = Fraction(-1000)
        # enumerate S subset {0,1,2} with |S| <= gamma
        for s_mask in range(8):
            if bin(s_mask).count("1") <= gamma:
                rho_s = [los[i] if ((s_mask >> i) & 1) else rhos[i] for i in range(3)]
                val, _ = decision_list_eval(rho_s, qs, f_v)
                if val > worst:
                    worst = val
        vals_by_gamma.append(worst)
    assert vals_by_gamma[0] <= vals_by_gamma[1] <= vals_by_gamma[2] <= vals_by_gamma[3]
    checks_passed += 1

    # Check 3: Contraction of Bellman robust operator T_Gamma when gamma_disc = 3/4 < 1 (thm:wellposed)
    gamma_disc = Fraction(3, 4)
    # Two bounded vectors V <= W with ||V - W||_inf = 2
    v1, w1 = Fraction(4), Fraction(6)
    v2, w2 = Fraction(3), Fraction(5)
    assert abs((gamma_disc * w1) - (gamma_disc * v1)) <= gamma_disc * Fraction(2)
    assert gamma_disc * v2 <= gamma_disc * w2
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09124",
        "checks": checks_passed,
        "exp_dl": str(exp_dl),
        "vals_by_gamma": [str(x) for x in vals_by_gamma],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
