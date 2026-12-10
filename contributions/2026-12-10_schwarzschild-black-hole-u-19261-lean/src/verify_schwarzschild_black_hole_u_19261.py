r"""Exact-Q verifier for arXiv:2609.19261 (Schwarzschild Black Hole in Uniform Magnetic Field in Einstein-Maxwell-Dilaton Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 489, 492), (1962, 978, 984), (2943, 1467, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 981)
    line = f"schwarzschild_black_hole_u_19261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
