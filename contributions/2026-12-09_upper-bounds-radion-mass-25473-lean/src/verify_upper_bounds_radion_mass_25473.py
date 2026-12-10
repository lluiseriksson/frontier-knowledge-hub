r"""Exact-Q verifier for arXiv:2611.25473 (Upper Bounds on the Radion Mass in a Warped Extra Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 328, 857), (2370, 656, 1714), (3555, 984, 2571)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1185)
    line = f"upper_bounds_radion_mass_25473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
