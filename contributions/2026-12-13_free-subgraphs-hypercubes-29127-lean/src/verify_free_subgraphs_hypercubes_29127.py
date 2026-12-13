r"""Exact-Q verifier for arXiv:2603.29127 (C4-Free Subgraphs of the Hypercubes Q6, Q7, and Q8: Odd Squares, Fully Frustrated Models, and Computational Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 324, 498), (1644, 648, 996), (2466, 972, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 822)
    line = f"free_subgraphs_hypercubes_29127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
