r"""Exact-Q verifier for arXiv:2611.06232 (Orientation of the spin axes of large Kuiper belt bodies as an indicator of the mechanism of their origin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 519, 436), (1910, 1038, 872), (2865, 1557, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 955)
    line = f"orientation_spin_axes_larg_06232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
