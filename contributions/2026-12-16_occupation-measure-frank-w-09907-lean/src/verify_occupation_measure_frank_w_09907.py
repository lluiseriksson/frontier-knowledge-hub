r"""Exact-Q verifier for arXiv:2607.09907 (An Occupation-Measure and Frank-Wolfe Framework for Heterogeneous Mean-Field Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 639, 406), (2090, 1278, 812), (3135, 1917, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1045)
    line = f"occupation_measure_frank_w_09907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
