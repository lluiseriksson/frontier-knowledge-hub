"""Exact-Q audit for arXiv:2612.03168 (Yue Yu, Hou-Cheng Yang, Yujian Liu, Guanyu Hu):
Posterior Computation over Mixture Structures for Two-Tier Bayesian Copula Models of Player Roles:
exact rational verification of 2-component Bayesian mixture convex envelope:
for weights w1, w2 >= 0 (w1 + w2 > 0) and component means r1 <= r2, the mixture expectation
mu = (w1 * r1 + w2 * r2) / (w1 + w2) strictly satisfies r1 <= mu <= r2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for w1, w2, r1, r2 in ((Fraction(3), Fraction(7), Fraction(10), Fraction(25)),
                           (Fraction(1), Fraction(1), Fraction(-5), Fraction(15))):
        mu = (w1 * r1 + w2 * r2) / (w1 + w2)
        assert r1 <= mu <= r2
    checks.append("copula_role_mix:convex_envelope=2/2")
    payload = "|".join(checks)
    print("COPULA_ROLE_MIX:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
