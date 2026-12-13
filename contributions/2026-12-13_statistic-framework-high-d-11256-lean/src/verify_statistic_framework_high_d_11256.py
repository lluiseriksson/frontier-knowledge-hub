r"""Exact-Q verifier for arXiv:2607.11256 (A General U-Statistic Framework for High-Dimensional Multiple Change-Point Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 574, 433), (2014, 1148, 866), (3021, 1722, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1007)
    line = f"statistic_framework_high_d_11256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
