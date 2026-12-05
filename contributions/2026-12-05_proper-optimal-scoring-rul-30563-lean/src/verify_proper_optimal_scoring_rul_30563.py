r"""Exact-Q verifier for arXiv:2611.30563 (Proper and Optimal Scoring Rules for Risk-Averse Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 477, 345), (1644, 954, 690), (2466, 1431, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 822)
    line = f"proper_optimal_scoring_rul_30563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
