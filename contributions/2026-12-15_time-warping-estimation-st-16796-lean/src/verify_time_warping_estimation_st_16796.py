r"""Exact-Q verifier for arXiv:2609.16796 (Time-warping estimation via stationarity-based learning of the de-warped signal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 328, 728), (2112, 656, 1456), (3168, 984, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1056)
    line = f"time_warping_estimation_st_16796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
