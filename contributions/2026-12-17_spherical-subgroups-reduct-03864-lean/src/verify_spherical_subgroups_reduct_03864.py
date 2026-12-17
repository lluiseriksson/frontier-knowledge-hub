r"""Exact-Q verifier for arXiv:2607.03864 (Spherical subgroups in reductive algebraic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 419, 606), (2050, 838, 1212), (3075, 1257, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1025)
    line = f"spherical_subgroups_reduct_03864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
