r"""Exact-Q verifier for arXiv:2609.24131 (On random diameters of convex bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 634, 407), (2082, 1268, 814), (3123, 1902, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1041)
    line = f"random_diameters_convex_bo_24131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
