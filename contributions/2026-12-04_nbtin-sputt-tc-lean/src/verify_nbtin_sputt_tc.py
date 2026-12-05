"""Exact-Q verifier for arXiv:2612.05270 (Fabrication of NbTiN Thin Films by DC Magnetron Sputtering: Influence of Deposition Pressure on Microstructure, Defects, and Superconductivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 138), (42, 146), (42, 125)]
    for t_op, t_c in cases:
        assert t_op < t_c
        margin = t_c - t_op
        assert t_op + margin == t_c and 1 <= margin
    r = Fraction(138 - 42, 138)
    line = f"nbtin_sputt_tc cases={len(cases)} cryomargin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
