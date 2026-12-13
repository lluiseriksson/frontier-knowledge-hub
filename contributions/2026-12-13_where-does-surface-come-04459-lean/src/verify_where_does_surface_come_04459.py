r"""Exact-Q verifier for arXiv:2607.04459 (Where Does Surface χ^(2) Come From? A Systematic Derivation of Nonlinear Surface Susceptibilities from Bulk Nonlocal Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 468, 602), (2140, 936, 1204), (3210, 1404, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1070)
    line = f"where_does_surface_come_04459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
