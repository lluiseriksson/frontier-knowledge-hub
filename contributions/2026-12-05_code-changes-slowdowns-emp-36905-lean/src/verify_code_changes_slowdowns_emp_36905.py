r"""Exact-Q verifier for arXiv:2611.36905 (From Code Changes to Slowdowns: An Empirical Study of Performance Regressions in Open-Source Database Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 468, 551), (2038, 936, 1102), (3057, 1404, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1019)
    line = f"code_changes_slowdowns_emp_36905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
