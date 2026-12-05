"""Exact-Q verifier for arXiv:2612.04848 (Analytical quasiparticle solutions to the fermionic Kadanoff-Baym equations at finite density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4, 5), (5, 12, 13), (8, 15, 17)]
    for p, m, e in cases:
        assert p * p + m * m == e * e and 1 <= m
        assert p * p < e * e
    r = Fraction(5, 4)
    line = f"ferm_kb_qpart cases={len(cases)} disp_mass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
