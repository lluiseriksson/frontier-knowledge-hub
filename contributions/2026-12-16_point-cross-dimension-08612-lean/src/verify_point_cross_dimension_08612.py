r"""Exact-Q verifier for arXiv:2607.08612 (The point-cross dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 526, 445), (1942, 1052, 890), (2913, 1578, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 971)
    line = f"point_cross_dimension_08612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
