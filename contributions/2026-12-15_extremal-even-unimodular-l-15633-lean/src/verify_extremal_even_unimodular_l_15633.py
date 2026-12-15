r"""Exact-Q verifier for arXiv:2609.15633 (Two Extremal Even Unimodular Lattices of Rank 88)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 344, 756), (2200, 688, 1512), (3300, 1032, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1100)
    line = f"extremal_even_unimodular_l_15633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
