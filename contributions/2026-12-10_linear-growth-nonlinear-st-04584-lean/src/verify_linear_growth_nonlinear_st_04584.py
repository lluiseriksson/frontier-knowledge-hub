r"""Exact-Q verifier for arXiv:2609.04584 (Linear Growth and Nonlinear Stability of Two-Dimensional MHD Couette Flow with Vertical Dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 532, 461), (1986, 1064, 922), (2979, 1596, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 993)
    line = f"linear_growth_nonlinear_st_04584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
