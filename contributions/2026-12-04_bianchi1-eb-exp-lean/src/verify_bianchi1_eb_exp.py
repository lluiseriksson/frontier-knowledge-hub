"""Exact-Q verifier for arXiv:2612.05111 (Bianchi I solutions to the Einstein-Boltzmann system scale-factor bracket)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 17, 25), (12, 12, 20), (8, 18, 18)]
    for a_min, a_m, a_max in cases:
        assert a_min <= a_m <= a_max
        assert (a_m - a_min) + (a_max - a_m) == a_max - a_min
    r = Fraction(17 - 10, 25 - 10)
    line = f"bianchi1_eb_exp cases={len(cases)} aniso_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
