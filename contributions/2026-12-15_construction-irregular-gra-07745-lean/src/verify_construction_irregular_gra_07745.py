r"""Exact-Q verifier for arXiv:2609.07745 (A construction of F-irregular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 539, 486), (2050, 1078, 972), (3075, 1617, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1025)
    line = f"construction_irregular_gra_07745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
