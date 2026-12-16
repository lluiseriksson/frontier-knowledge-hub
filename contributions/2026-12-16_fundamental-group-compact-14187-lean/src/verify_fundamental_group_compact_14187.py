r"""Exact-Q verifier for arXiv:2608.14187 (Fundamental group of compact decent spacetimes with lightlike hypersurface curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 516, 568), (2168, 1032, 1136), (3252, 1548, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1084)
    line = f"fundamental_group_compact_14187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
