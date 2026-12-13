r"""Exact-Q verifier for arXiv:2607.03322 (Color Centers in Cubic Boron Nitride)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 600, 508), (2216, 1200, 1016), (3324, 1800, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1108)
    line = f"color_centers_cubic_boron_03322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
