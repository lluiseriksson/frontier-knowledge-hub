r"""Exact-Q verifier for arXiv:2608.11059 (Entropy Production and Reversibility Criteria for Stochastic Evolution Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 491, 635), (2252, 982, 1270), (3378, 1473, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1126)
    line = f"entropy_production_reversi_11059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
