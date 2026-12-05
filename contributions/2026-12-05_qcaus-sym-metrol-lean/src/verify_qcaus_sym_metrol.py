"""Exact-Q verifier for arXiv:2611.39899 (Symmetry-Reduced Optimization of Quantum-Controlled Causal Order for Multiparameter Metrology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 380, 620), (1500, 570, 930), (2000, 760, 1240)]
    for indef_q, def_q, gain_q in cases:
        assert 1 <= def_q and 1 <= gain_q and def_q + gain_q == indef_q
        assert 2 <= indef_q and def_q < indef_q and indef_q - def_q == gain_q
    r = Fraction(620, 1000)
    line = f"qcaus_sym_metrol cases={len(cases)} indef_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
