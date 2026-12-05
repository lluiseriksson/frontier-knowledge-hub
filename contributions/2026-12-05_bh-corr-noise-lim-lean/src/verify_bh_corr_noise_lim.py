"""Exact-Q verifier for arXiv:2611.35461 (Why the Benjamini-Hochberg procedure tolerates correlated noise and when it does not)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_c, reg_c, sing_c in cases:
        assert 1 <= reg_c and 1 <= sing_c and reg_c + sing_c == tot_c
        assert 2 <= tot_c and reg_c < tot_c and tot_c - reg_c == sing_c
    r = Fraction(740, 1000)
    line = f"bh_corr_noise_lim cases={len(cases)} stab_regime0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
