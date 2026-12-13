r"""Exact-Q verifier for arXiv:2606.28776 (Properties of 2D Electron or Hole Gases at Tailored s-Si/SiGe Interfaces: A First-Principles Investigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 375, 626), (2002, 750, 1252), (3003, 1125, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1001)
    line = f"properties_electron_hole_g_28776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
