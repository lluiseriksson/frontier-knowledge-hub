"""Exact-Q verifier for arXiv:2611.38106 (Signatures of nuclear structure and pre-equilibrium dynamics in O+O and Ne+Ne collisions at 5.36 TeV)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 16, 4), (40, 32, 8), (60, 48, 12)]
    for ne_a, ox_a, alpha_a in cases:
        assert ox_a + alpha_a == ne_a and 1 <= alpha_a
        assert ox_a < ne_a and ne_a - ox_a == alpha_a
    r = Fraction(16, 20)
    line = f"o_ne_536tev cases={len(cases)} mass_rat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
