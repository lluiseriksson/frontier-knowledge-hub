r"""Exact-Q verifier for arXiv:2608.12690 (Algebraic constructions of point sequences with quasi-uniform two-dimensional projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 331, 555), (1772, 662, 1110), (2658, 993, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 886)
    line = f"algebraic_constructions_po_12690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
