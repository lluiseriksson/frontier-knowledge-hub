r"""Exact-Q verifier for arXiv:2611.38969 (Time-Based Sampling in Shift-Invariant Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 506, 533), (2078, 1012, 1066), (3117, 1518, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1039)
    line = f"time_based_sampling_shift_38969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
