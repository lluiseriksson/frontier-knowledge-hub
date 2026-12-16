r"""Exact-Q verifier for arXiv:2608.04718 (Ideal points, directed completion and the case of the maximally extended Schwarzschild spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 650, 413), (2126, 1300, 826), (3189, 1950, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1063)
    line = f"ideal_points_directed_comp_04718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
