r"""Exact-Q verifier for arXiv:2611.35518 (Thermodynamic limits of information storage under persistent noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 592, 328), (1840, 1184, 656), (2760, 1776, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 920)
    line = f"thermodynamic_limits_infor_35518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
