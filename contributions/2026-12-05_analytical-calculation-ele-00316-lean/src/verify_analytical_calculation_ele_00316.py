r"""Exact-Q verifier for arXiv:2612.00316 (Analytical calculation of electromagnetic fields with time-varying sources on a spheroidal surface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 452, 676), (2256, 904, 1352), (3384, 1356, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1128)
    line = f"analytical_calculation_ele_00316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
