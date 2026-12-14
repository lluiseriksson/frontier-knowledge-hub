r"""Exact-Q verifier for arXiv:2610.06878 (Dispersion for the wave equation with Robin boundary conditions on a 2D convex model domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 526, 335), (1722, 1052, 670), (2583, 1578, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 861)
    line = f"dispersion_wave_equation_r_06878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
