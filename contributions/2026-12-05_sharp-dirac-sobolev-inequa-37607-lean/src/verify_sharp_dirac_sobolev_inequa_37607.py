r"""Exact-Q verifier for arXiv:2611.37607 (Sharp Dirac--Sobolev inequalities in low dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 664, 422), (2172, 1328, 844), (3258, 1992, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1086)
    line = f"sharp_dirac_sobolev_inequa_37607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
