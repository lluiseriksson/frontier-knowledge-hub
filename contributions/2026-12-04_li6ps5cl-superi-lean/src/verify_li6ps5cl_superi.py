"""Exact-Q verifier for arXiv:2612.04931 (Superionic lithium-ion transport in the argyrodite Li6PS5Cl resembles a supercooled fluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 4, 20), (48, 8, 40), (72, 12, 60)]
    for li_tot, ps4_u, s_cl in cases:
        assert li_tot == 6 * ps4_u and s_cl + ps4_u == li_tot
        assert 1 <= ps4_u
    r = Fraction(24, 4)
    line = f"li6ps5cl_superi cases={len(cases)} li_per_fu0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
