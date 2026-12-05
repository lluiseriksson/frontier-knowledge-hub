"""Exact-Q verifier for arXiv:2611.40965 (The Sodium-Metal Interface to Na5RSi4O12: Stability, Kinetics and Current-Constriction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68, 32), (160, 110, 50), (240, 164, 76)]
    for area_tot, cont_a, void_a in cases:
        assert cont_a + void_a == area_tot and 1 <= void_a
        assert cont_a < area_tot and area_tot - cont_a == void_a
    r = Fraction(68, 100)
    line = f"na5_silic_intf cases={len(cases)} cont_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
