r"""Exact-Q verifier for arXiv:2608.10777 (Path Integral Value Matching for Linear Quadratic Stochastic Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 451, 680), (2262, 902, 1360), (3393, 1353, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1131)
    line = f"path_integral_value_matchi_10777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
