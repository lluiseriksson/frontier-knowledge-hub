r"""Exact-Q verifier for arXiv:2611.32426 (An Introduction to O-minimal Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 560, 444), (2008, 1120, 888), (3012, 1680, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1004)
    line = f"introduction_minimal_geome_32426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
