"""Exact-Q verifier for tiered school-lottery equal-budget dominance & cumulative first-order stochastic dominance (arXiv:2612.03607)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Equal budgets across 3 tiers (Tier 1: {s1,s2} budget 1/2; Tier 2: {s3,s4} budget 1/3; Tier 3: {s5} budget 1/6)
    # Two families with identical tier budgets (1/2, 1/3, 1/6) but different within-tier preferences:
    p_A = [Fraction(1, 3), Fraction(1, 6), Fraction(1, 4), Fraction(1, 12), Fraction(1, 6)]
    p_B = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 6), Fraction(1, 6), Fraction(1, 6)]
    tier_A = [p_A[0] + p_A[1], p_A[2] + p_A[3], p_A[4]]
    tier_B = [p_B[0] + p_B[1], p_B[2] + p_B[3], p_B[4]]
    # Cumulative tier cutoffs match identically (1/2, 5/6, 1) and total probability = 1
    cum_A = [tier_A[0], tier_A[0] + tier_A[1], sum(tier_A)]
    cum_B = [tier_B[0], tier_B[0] + tier_B[1], sum(tier_B)]
    tier_ok = (tier_A == tier_B == [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)] and
               cum_A == cum_B == [Fraction(1, 2), Fraction(5, 6), Fraction(1)])
    ok &= tier_ok
    lines.append(f"equal_tier_budgets: tiers={[str(x) for x in tier_A]} cum={[str(x) for x in cum_A]} ok={tier_ok}")

    # 2. First-order stochastic dominance (FOSD) implies higher expected utility for ALL weakly decreasing utilities u1 >= u2 >= u3 >= 0!
    # Compare lottery p = (1/2, 1/3, 1/6) vs q = (1/3, 1/3, 1/3): p FOSD-dominates q (cum: (1/2,5/6,1) >= (1/3,2/3,1))
    p = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    q = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    fosd_ok = True
    for u1, u2, u3 in [(Fraction(10), Fraction(4), Fraction(1)), (Fraction(5), Fraction(5), Fraction(0)), (Fraction(9), Fraction(2), Fraction(2))]:
        ep = p[0] * u1 + p[1] * u2 + p[2] * u3
        eq = q[0] * u1 + q[1] * u2 + q[2] * u3
        # Exact Abel summation by parts: E_p[u] - E_q[u] = (P1 - Q1)*(u1 - u2) + (P2 - Q2)*(u2 - u3)
        abel = (p[0] - q[0]) * (u1 - u2) + ((p[0] + p[1]) - (q[0] + q[1])) * (u2 - u3)
        if ep - eq != abel or ep < eq:
            fosd_ok = False
    ok &= fosd_ok
    lines.append(f"fosd_abel_summation_expected_utility_dominance={fosd_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
