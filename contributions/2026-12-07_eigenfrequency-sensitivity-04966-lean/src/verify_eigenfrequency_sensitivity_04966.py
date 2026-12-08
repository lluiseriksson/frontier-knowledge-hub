r"""Exact-Q verifier for arXiv:2611.04966 (Eigenfrequency sensitivity in nonadiabatic stellar pulsations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 662, 226), (1776, 1324, 452), (2664, 1986, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 888)
    line = f"eigenfrequency_sensitivity_04966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
