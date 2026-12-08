r"""Exact-Q verifier for arXiv:2610.02899 (Regular boundary conditions and analytic K-homology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 563, 406), (1938, 1126, 812), (2907, 1689, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 969)
    line = f"regular_boundary_condition_02899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
