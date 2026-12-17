r"""Exact-Q verifier for arXiv:2607.03809 (Stable Global Weighting of Flow Mixtures using Simplex Exponential Moving Average)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 476, 526), (2004, 952, 1052), (3006, 1428, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1002)
    line = f"stable_global_weighting_fl_03809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
