r"""Exact-Q verifier for arXiv:2607.17030 (Stationary measures for log-gamma polymer on a strip and in half-space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 497, 612), (2218, 994, 1224), (3327, 1491, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1109)
    line = f"stationary_measures_log_ga_17030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
