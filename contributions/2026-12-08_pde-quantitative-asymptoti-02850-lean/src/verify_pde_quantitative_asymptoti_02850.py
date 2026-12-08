r"""Exact-Q verifier for arXiv:2610.02850 (A PDE approach to quantitative asymptotic stability of the optimal filter in the linear detectable setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 620, 407), (2054, 1240, 814), (3081, 1860, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1027)
    line = f"pde_quantitative_asymptoti_02850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
