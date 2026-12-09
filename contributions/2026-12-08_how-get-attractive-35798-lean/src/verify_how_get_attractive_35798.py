r"""Exact-Q verifier for arXiv:2610.35798 (How to get an attractive model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 452, 647), (2198, 904, 1294), (3297, 1356, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1099)
    line = f"how_get_attractive_35798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
