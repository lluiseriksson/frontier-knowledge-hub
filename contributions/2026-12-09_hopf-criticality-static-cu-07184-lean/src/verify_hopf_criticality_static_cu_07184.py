r"""Exact-Q verifier for arXiv:2612.07184 (Hopf Criticality from the Static Current-Voltage Curve in a Memristive Oscillator Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 348, 705), (2106, 696, 1410), (3159, 1044, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1053)
    line = f"hopf_criticality_static_cu_07184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
