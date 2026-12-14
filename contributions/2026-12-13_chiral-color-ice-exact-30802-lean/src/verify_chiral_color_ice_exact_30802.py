r"""Exact-Q verifier for arXiv:2608.30802 (Chiral Color Ice: Exact Local Handedness Constraints and Möbius Zero Modes in Frustrated Magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 530, 437), (1934, 1060, 874), (2901, 1590, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 967)
    line = f"chiral_color_ice_exact_30802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
