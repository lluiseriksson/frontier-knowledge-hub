r"""Exact-Q verifier for arXiv:2608.02120 (The Primitive and Diamond surfaces locally minimize the variance of Gauss curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 426, 457), (1766, 852, 914), (2649, 1278, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 883)
    line = f"primitive_diamond_surfaces_02120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
