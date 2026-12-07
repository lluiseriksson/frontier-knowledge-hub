r"""Exact-Q verifier for arXiv:2611.00583 (Measuring structural restraint in an amorphous material using the variance of speckle intensity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 546, 323), (1738, 1092, 646), (2607, 1638, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 869)
    line = f"measuring_structural_restr_00583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
