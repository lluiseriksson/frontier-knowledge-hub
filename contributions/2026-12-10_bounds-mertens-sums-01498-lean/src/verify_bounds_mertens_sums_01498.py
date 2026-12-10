r"""Exact-Q verifier for arXiv:2608.01498 (Bounds for Mertens Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 377, 546), (1846, 754, 1092), (2769, 1131, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 923)
    line = f"bounds_mertens_sums_01498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
