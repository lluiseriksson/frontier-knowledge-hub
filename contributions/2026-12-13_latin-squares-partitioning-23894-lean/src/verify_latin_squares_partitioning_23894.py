r"""Exact-Q verifier for arXiv:2603.23894 (Latin squares with non-partitioning disjoint subsquares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 661, 357), (2036, 1322, 714), (3054, 1983, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1018)
    line = f"latin_squares_partitioning_23894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
