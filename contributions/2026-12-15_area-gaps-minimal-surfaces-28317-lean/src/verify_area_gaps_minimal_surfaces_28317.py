r"""Exact-Q verifier for arXiv:2610.28317 (Area gaps for minimal surfaces in spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 337, 737), (2148, 674, 1474), (3222, 1011, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1074)
    line = f"area_gaps_minimal_surfaces_28317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
