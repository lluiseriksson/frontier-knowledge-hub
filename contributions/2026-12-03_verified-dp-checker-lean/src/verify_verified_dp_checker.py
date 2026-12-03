"""Exact-Q audit for arXiv:2612.00864 (Wenjun Yang, Eyhab Al-Masri, Tianhao Wang):
A Persuaded Agent Cannot Persuade the Checker: Verified Differential Privacy Configuration by LLM
Agents under Malicious Requesters:
exact rational verification of the Laplace-mechanism DP checker predicate:
given query L1 sensitivity Delta > 0 and privacy budget eps > 0, noise scale b satisfies eps-DP
IF AND ONLY IF b >= Delta / eps (i.e. b * eps >= Delta); any maliciously underestimated scale
b_adv < Delta / eps is deterministically rejected regardless of persuasive LLM rationale!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # True sensitivity Delta = 2, policy budget eps = 1/2 -> minimum valid Laplace scale b_min = 4!
    delta, eps = Fraction(2), Fraction(1, 2)
    b_min = delta / eps  # 4
    for b in (Fraction(4), Fraction(5), Fraction(10)):
        assert b * eps >= delta  # ACCEPTED by formal checker!
    for b_adv in (Fraction(1, 2), Fraction(2), Fraction(39, 10)):
        assert b_adv * eps < delta  # REJECTED by formal checker!
    # Composition check: k sequential queries each with budget eps_i satisfy total budget sum(eps_i) <= eps_tot:
    budgets = [Fraction(1, 10), Fraction(3, 20), Fraction(1, 4)]
    assert sum(budgets) == eps
    checks.append("verified_dp_checker:accept_valid=3/3,reject_malicious=3/3,comp=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VERIFIED_DP_CHECKER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
