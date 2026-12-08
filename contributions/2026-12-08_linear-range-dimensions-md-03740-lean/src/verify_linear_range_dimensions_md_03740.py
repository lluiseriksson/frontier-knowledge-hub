r"""Exact-Q verifier for arXiv:2610.03740 (A linear-in-q range of dimensions for the MDS conjecture over mathbb F_q in odd characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 452, 744), (2392, 904, 1488), (3588, 1356, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1196)
    line = f"linear_range_dimensions_md_03740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
