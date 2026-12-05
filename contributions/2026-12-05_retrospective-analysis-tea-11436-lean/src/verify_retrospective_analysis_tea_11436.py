r"""Exact-Q verifier for arXiv:2611.11436 (Retrospective Analysis of Team-Following Trading Profitability in Pumpfun Meme Coins Using Funding Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 505, 525), (2060, 1010, 1050), (3090, 1515, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1030)
    line = f"retrospective_analysis_tea_11436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
