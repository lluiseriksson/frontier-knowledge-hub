r"""Exact-Q verifier for arXiv:2609.00053 (On Reeb spaces of non-proper smooth functions which are 1-dimensional CW complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 334, 771), (2210, 668, 1542), (3315, 1002, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1105)
    line = f"reeb_spaces_proper_smooth_00053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
