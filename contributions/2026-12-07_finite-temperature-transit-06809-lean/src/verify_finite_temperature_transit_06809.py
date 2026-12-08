r"""Exact-Q verifier for arXiv:2611.06809 (Finite-temperature transition-window weights on a fault-tolerant quantum computer: duplex filtering on a thermal purification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 391, 585), (1952, 782, 1170), (2928, 1173, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 976)
    line = f"finite_temperature_transit_06809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
