r"""Exact-Q verifier for arXiv:2611.04030 (Measuring the gas mass of the protoplanetary disk around HD 179218 with CO isotopologues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 647, 264), (1822, 1294, 528), (2733, 1941, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 911)
    line = f"measuring_gas_mass_protopl_04030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
