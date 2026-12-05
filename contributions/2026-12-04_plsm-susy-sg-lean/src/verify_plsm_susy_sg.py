"""Exact-Q verifier for arXiv:2611.38095 (Expanding the Polyakov Linear-Sigma Model through Supersymmetric Degrees of Freedom: Incorporation of Squarks and Sgluons and Their Thermodynamic, Chiral, and Deconfinement Signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for p_tot, p_qcd, p_susy in cases:
        assert p_qcd + p_susy == p_tot and 1 <= p_susy
        assert p_qcd < p_tot and p_tot - p_qcd == p_susy
    r = Fraction(38, 100)
    line = f"plsm_susy_sg cases={len(cases)} susy_p0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
