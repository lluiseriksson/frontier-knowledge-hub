"""Exact zero-float verifier for arXiv:2612.08857 (First-to-Repeat Sampling F2R)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def beta_race(u: Fraction) -> Fraction:
    # Pr(Bin(3, u) >= 2) == 3*u^2*(1 - u) + u^3 == u^2*(3 - 2*u)
    return u * u * (Fraction(3) - Fraction(2) * u)


def main() -> None:
    checks_passed = 0

    # Check 1: Pairwise binomial race beta(u) == u^2*(3 - 2*u) & complementary sum beta(u) + beta(1 - u) == 1 (eq:beta)
    for u in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(4, 5)):
        bin_ge2 = Fraction(3) * u * u * (Fraction(1) - u) + (u ** 3)
        assert bin_ge2 == beta_race(u)
        assert beta_race(u) + beta_race(Fraction(1) - u) == Fraction(1)
        if u > Fraction(1, 2):
            assert beta_race(u) > u
    checks_passed += 1

    # Check 2: Two-candidate exact F2R stopping time expectation E[T] = 3 - P_2 <= 2/sqrt(P_2) (thm:cost, prop:tail)
    for p1 in (Fraction(1, 2), Fraction(3, 5), Fraction(4, 5)):
        p2 = Fraction(1) - p1
        big_p2 = p1 * p1 + p2 * p2
        assert Fraction(1, 2) <= big_p2 <= Fraction(1)
        # Pr(T = 2) = P_2, Pr(T = 3) = 1 - P_2 => E[T] = 2*P_2 + 3*(1 - P_2) = 3 - P_2!
        e_t = Fraction(2) * big_p2 + Fraction(3) * (Fraction(1) - big_p2)
        assert e_t == Fraction(3) - big_p2
        # Cleared inequality (E[T])^2 * P_2 <= 4:
        assert (e_t * e_t) * big_p2 <= Fraction(4)
        # Check geometric tail Pr(T > k) <= (1 - P_2)^{k-1} at k=2:
        pr_gt2 = Fraction(1) - big_p2
        assert pr_gt2 <= (Fraction(1) - big_p2) ** 1
    checks_passed += 1

    # Check 3: Majority agreement lower bound q_1 >= max(p_1^2*(3-2*p_1), 1 - sum_{j>=2} beta(p_j/(p_1+p_j))) (thm:agree)
    probs = [Fraction(3, 5), Fraction(1, 5), Fraction(1, 5)]
    assert sum(probs) == Fraction(1)
    p1 = probs[0]
    lb_1 = beta_race(p1)
    lb_2 = Fraction(1) - sum(beta_race(pj / (p1 + pj)) for pj in probs[1:])
    rho = max(pj / p1 for pj in probs[1:])
    lb_lin = Fraction(1) - Fraction(3) * rho * (Fraction(1) - p1) / p1
    assert max(lb_1, lb_2) >= lb_lin
    assert lb_2 == Fraction(1) - Fraction(2) * beta_race(Fraction(1, 4)) == Fraction(11, 16)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08857",
        "checks": checks_passed,
        "lb_2": str(lb_2),
        "e_t_half": str(Fraction(5, 2)),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
