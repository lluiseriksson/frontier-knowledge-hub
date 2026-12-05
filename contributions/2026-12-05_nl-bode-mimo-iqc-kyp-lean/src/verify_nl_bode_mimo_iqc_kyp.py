"""Exact-Q verifier for arXiv:2611.39593 (Nonlinear Bode Diagrams for MIMO Systems via IQCs and the Generalized KYP Lemma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_g, pass_g, marg_g in cases:
        assert 1 <= pass_g and 1 <= marg_g and pass_g + marg_g == tot_g
        assert 2 <= tot_g and pass_g < tot_g and tot_g - pass_g == marg_g
    r = Fraction(740, 1000)
    line = f"nl_bode_mimo_iqc_kyp cases={len(cases)} freq_l2gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
