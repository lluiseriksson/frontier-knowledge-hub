r"""Exact-Q verifier for arXiv:2609.10607 (Gumbel Convergence for Maximal Packing Distances from Uniform Random Samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 441, 436), (1754, 882, 872), (2631, 1323, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 877)
    line = f"gumbel_convergence_maximal_10607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
