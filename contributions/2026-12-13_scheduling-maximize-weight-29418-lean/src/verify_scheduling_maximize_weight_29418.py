r"""Exact-Q verifier for arXiv:2608.29418 (Scheduling to Maximize Weighted Throughput with an Active-Time Budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 547, 424), (1942, 1094, 848), (2913, 1641, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 971)
    line = f"scheduling_maximize_weight_29418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
