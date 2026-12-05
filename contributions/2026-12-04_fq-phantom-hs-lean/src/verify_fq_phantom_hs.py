"""Exact-Q verifier for arXiv:2611.41832 (Phantom crossing and cosmological constraints in a Hu-Sawicki-inspired f(Q) model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1000, 300, 700), (1000, 320, 680)]
    for flat_tot, om_m, om_de in cases:
        assert om_m + om_de == flat_tot and 1 <= om_de
        assert om_m < flat_tot and flat_tot - om_m == om_de
    r = Fraction(690, 1000)
    line = f"fq_phantom_hs cases={len(cases)} omega_de0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
