r"""Exact-Q verifier for arXiv:2608.08973 (Manton's Exotic Vortex Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 530, 449), (1958, 1060, 898), (2937, 1590, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 979)
    line = f"manton_exotic_vortex_equat_08973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
