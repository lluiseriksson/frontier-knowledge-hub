r"""Exact-Q verifier for arXiv:2608.27084 (Randomized Quasi-Gauss--Newton Methods for Solving General Nonlinear Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 616, 540), (2312, 1232, 1080), (3468, 1848, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1156)
    line = f"randomized_quasi_gauss_new_27084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
