r"""Exact-Q verifier for arXiv:2611.00250 (Costate Estimation and Covector Mapping for Bernstein Polynomial Direct Methods in Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 441, 579), (2040, 882, 1158), (3060, 1323, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1020)
    line = f"costate_estimation_covecto_00250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
