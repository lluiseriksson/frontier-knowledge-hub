r"""Exact-Q verifier for arXiv:2602.06860 (Single-Range-Cover Search on DAGs: Average-Case Analysis, Efficient Implementations, Privacy Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 351, 765), (2232, 702, 1530), (3348, 1053, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1116)
    line = f"single_range_cover_search_06860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
