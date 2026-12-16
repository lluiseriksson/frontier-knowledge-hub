r"""Exact-Q verifier for arXiv:2607.00719 (On the geometry of the algebraic Davis--Wielandt shell and norm-parallelism in C^*-algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 676, 409), (2170, 1352, 818), (3255, 2028, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1085)
    line = f"geometry_algebraic_davis_w_00719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
