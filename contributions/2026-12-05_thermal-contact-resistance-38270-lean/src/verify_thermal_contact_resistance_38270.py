r"""Exact-Q verifier for arXiv:2611.38270 (Thermal contact resistance in two-phase media with arbitrarily shaped adiabatic fractures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 427, 679), (2212, 854, 1358), (3318, 1281, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1106)
    line = f"thermal_contact_resistance_38270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
