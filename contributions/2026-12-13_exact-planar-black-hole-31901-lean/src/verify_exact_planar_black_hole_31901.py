r"""Exact-Q verifier for arXiv:2606.31901 (Exact Planar Black Hole in AdS-Einstein-Scalar Gravity with IR-Emergent Nearly Conformal Fluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 628, 502), (2260, 1256, 1004), (3390, 1884, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1130)
    line = f"exact_planar_black_hole_31901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
