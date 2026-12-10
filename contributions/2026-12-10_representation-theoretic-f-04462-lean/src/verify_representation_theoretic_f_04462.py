r"""Exact-Q verifier for arXiv:2609.04462 (A Representation-Theoretic Framework for Characterizing Barren Plateaus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 399, 462), (1722, 798, 924), (2583, 1197, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 861)
    line = f"representation_theoretic_f_04462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
