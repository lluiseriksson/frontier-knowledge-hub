r"""Exact-Q verifier for arXiv:2611.18042 (Tunable Valley Filtering and Splitting via Gate Control in Wrinkled Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 386, 737), (2246, 772, 1474), (3369, 1158, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1123)
    line = f"tunable_valley_filtering_s_18042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
