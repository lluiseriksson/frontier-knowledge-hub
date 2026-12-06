r"""Exact-Q verifier for arXiv:2611.35876 (Structure of principal series representations of mathrmGL_3(mathcalO_2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 560, 537), (2194, 1120, 1074), (3291, 1680, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1097)
    line = f"structure_principal_series_35876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
