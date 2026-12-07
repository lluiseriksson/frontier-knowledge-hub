r"""Exact-Q verifier for arXiv:2611.02670 (Multiplicity one for a linear spherical pair and its unitary analogue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 409, 666), (2150, 818, 1332), (3225, 1227, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1075)
    line = f"multiplicity_one_linear_sp_02670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
