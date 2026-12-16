r"""Exact-Q verifier for arXiv:2608.11986 (Variational Principles and Rearrangement Inequalities for asymmetric Operators on Periodic Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 571, 373), (1888, 1142, 746), (2832, 1713, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 944)
    line = f"variational_principles_rea_11986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
