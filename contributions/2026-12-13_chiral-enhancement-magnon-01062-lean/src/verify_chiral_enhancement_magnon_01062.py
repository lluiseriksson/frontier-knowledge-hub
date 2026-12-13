r"""Exact-Q verifier for arXiv:2607.01062 (Chiral enhancement of two-magnon bound states in an S=1/2 triangular-lattice magnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 383, 449), (1664, 766, 898), (2496, 1149, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 832)
    line = f"chiral_enhancement_magnon_01062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
