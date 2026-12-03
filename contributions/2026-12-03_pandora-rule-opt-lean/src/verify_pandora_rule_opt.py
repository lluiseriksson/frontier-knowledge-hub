"""Exact-Q audit for arXiv:2612.02097 (Michael Choi):
Understanding Pandora's Rule: Why It Works and When It Works:
exact rational verification of Weitzman's Pandora's Box reservation-price index rule:
for two independent two-point boxes i in {1, 2} with prize v_i > 0, win prob p_i in (0, 1],
and inspection cost c_i > 0, reservation value sigma_i = v_i - c_i / p_i solves E[max(X_i - sigma_i, 0)] == c_i;
inspecting box 1 before box 2 beats box 2 before box 1 by exact pairwise-regret advantage
p_1 * p_2 * (sigma_1 - sigma_2) >= 0 whenever sigma_1 >= sigma_2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Two-point box i: pays v_i with prob p_i, else 0; cost c_i -> sigma_i = v_i - c_i / p_i:
    # Strategy (1 then 2): open 1 (-c1); if 1 wins (prob p1) take v1 and stop (if v1 >= sigma2);
    # else open 2 (-c2) and get p2*v2! Wait: assuming v1 >= v2 >= sigma1 >= sigma2 > 0:
    # Payoff(1->2) = -c1 + p1*v1 + (1 - p1)*(-c2 + p2*v2) = p1*sigma1 + (1 - p1)*p2*sigma2!
    # Payoff(2->1) = p2*sigma2 + (1 - p2)*p1*sigma1!
    # EXACT DIFFERENCE: Payoff(1->2) - Payoff(2->1) == p1 * p2 * (sigma1 - sigma2)!!
    cases = [
        (Fraction(10), Fraction(1, 2), Fraction(1), Fraction(8), Fraction(1, 4), Fraction(1)),
        (Fraction(12), Fraction(1, 3), Fraction(1), Fraction(10), Fraction(1, 2), Fraction(2)),
    ]
    for v1, p1, c1, v2, p2, c2 in cases:
        s1 = v1 - c1 / p1
        s2 = v2 - c2 / p2
        assert s1 > s2 > 0
        u12 = -c1 + p1 * v1 + (1 - p1) * (-c2 + p2 * v2)
        u21 = -c2 + p2 * v2 + (1 - p2) * (-c1 + p1 * v1)
        assert u12 == p1 * s1 + (1 - p1) * p2 * s2
        assert u21 == p2 * s2 + (1 - p2) * p1 * s1
        assert u12 - u21 == p1 * p2 * (s1 - s2) > 0
    checks.append("pandora_rule_opt:pairwise_regret_exact=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PANDORA_RULE_OPT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
