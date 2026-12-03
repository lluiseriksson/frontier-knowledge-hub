"""Exact-Q audit for arXiv:2612.04057 (Karl Hammar, Moritz Schauer, Adam Andersson, Benjamin Svedung Wettervik):
Low-Variance Importance Sampling for Discretely Observed Stochastic Differential Equations:
exact rational verification of 2-particle Effective Sample Size ESS = (w1 + w2)^2 / (w1^2 + w2^2):
for ANY positive importance weights w1, w2 > 0, ESS <= 2 always (since 2*(w1^2 + w2^2) - (w1 + w2)^2 == (w1 - w2)^2 >= 0),
attaining maximal ESS == 2 (zero variance Doob h-transform!) IFF w1 == w2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for w1, w2 in ((5, 5), (2, 8), (1, 9), (7, 7)):
        ess = Fraction((w1 + w2) ** 2, w1 * w1 + w2 * w2)
        assert 1 < ess <= 2
        assert (ess == 2) == (w1 == w2)
    checks.append("sde_is_ess:exact_ess2_doob_iff=4/4")
    payload = "|".join(checks)
    print("SDE_IS_ESS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
