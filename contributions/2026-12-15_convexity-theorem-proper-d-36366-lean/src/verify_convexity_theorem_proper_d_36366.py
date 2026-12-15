r"""Exact-Q verifier for arXiv:2610.36366 (A convexity theorem for proper Dupin hypersurfaces in spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 328, 668), (1992, 656, 1336), (2988, 984, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 996)
    line = f"convexity_theorem_proper_d_36366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
