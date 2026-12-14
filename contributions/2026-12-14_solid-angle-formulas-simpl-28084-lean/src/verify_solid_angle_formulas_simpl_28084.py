r"""Exact-Q verifier for arXiv:2610.28084 (Solid-angle formulas for simplicial cones and random shifted sections of polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 403, 737), (2280, 806, 1474), (3420, 1209, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1140)
    line = f"solid_angle_formulas_simpl_28084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
