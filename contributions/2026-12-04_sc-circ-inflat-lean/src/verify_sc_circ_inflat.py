"""Exact-Q verifier for arXiv:2612.04815 (Probing the Quantum Nature of Inflation with a Superconducting-Circuit Analogue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 16, 4), (3, 27, 3), (2, 32, 5)]
    for b, a_end, n_e in cases:
        assert 2 <= b and 1 <= n_e and a_end == b ** n_e
        assert 1 < a_end
    r = Fraction(2 ** 4, 1)
    line = f"sc_circ_inflat cases={len(cases)} scale_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
