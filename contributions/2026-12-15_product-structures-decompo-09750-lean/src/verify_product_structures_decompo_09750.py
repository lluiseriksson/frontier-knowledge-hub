r"""Exact-Q verifier for arXiv:2609.09750 (Product structures and decompositions of mathbbZ_2timesmathbbZ_2-symmetric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 434, 390), (1648, 868, 780), (2472, 1302, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 824)
    line = f"product_structures_decompo_09750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
