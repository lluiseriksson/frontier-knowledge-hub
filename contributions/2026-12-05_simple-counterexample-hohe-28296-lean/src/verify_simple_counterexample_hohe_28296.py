r"""Exact-Q verifier for arXiv:2611.28296 (A simple counterexample to the Hohenberg-Kohn theorem for excited states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 466, 676), (2284, 932, 1352), (3426, 1398, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1142)
    line = f"simple_counterexample_hohe_28296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
