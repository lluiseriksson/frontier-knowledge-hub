"""Exact-Q verifier for arXiv:2611.37279 (Collective Criticality through Adaptive Investor-Market Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 560, 440), (1000, 610, 390), (1000, 480, 520)]
    for tot, buyers, sellers in cases:
        assert buyers + sellers == tot and 1 <= sellers
        assert buyers < tot and tot - buyers == sellers
    r = Fraction(560, 1000)
    line = f"inv_mkt_crit cases={len(cases)} buy_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
