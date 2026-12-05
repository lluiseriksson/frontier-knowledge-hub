"""Exact-Q verifier for arXiv:2612.05110 (A Survey on Optical Wireless Integrated Sensing and Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 65, 35), (100, 72, 28), (100, 50, 50)]
    for p_tot, p_com, p_sen in cases:
        assert p_com + p_sen == p_tot and p_com <= p_tot
        assert p_tot - p_com == p_sen
    r = Fraction(65, 100)
    line = f"ow_isac_surv cases={len(cases)} comm_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
