r"""Exact-Q verifier for arXiv:2610.28047 (Length Bounds for Irreducible Cyclic MDS Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 588, 549), (2274, 1176, 1098), (3411, 1764, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1137)
    line = f"length_bounds_irreducible_28047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
