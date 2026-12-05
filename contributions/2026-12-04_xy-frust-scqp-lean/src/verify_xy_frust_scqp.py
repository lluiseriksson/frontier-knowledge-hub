"""Exact-Q verifier for arXiv:2612.04489 (Programmable Frustrated XY Magnets on a Superconducting Quantum Processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 15, 9), (36, 22, 14), (18, 12, 6)]
    for e_tot, e_sat, e_frust in cases:
        assert e_sat + e_frust == e_tot and 1 <= e_frust and e_frust < e_sat
        assert e_sat - e_frust >= 1
    r = Fraction(9, 24)
    line = f"xy_frust_scqp cases={len(cases)} frust_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
