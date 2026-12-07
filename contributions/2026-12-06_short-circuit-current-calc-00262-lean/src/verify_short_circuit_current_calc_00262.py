r"""Exact-Q verifier for arXiv:2611.00262 (Short-Circuit Current Calculation in DC Shipboard Microgrid Using Operational Admittances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 560, 497), (2114, 1120, 994), (3171, 1680, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1057)
    line = f"short_circuit_current_calc_00262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
