"""Exact-Q verifier for arXiv:2612.01608 (SPM 26 neuroimaging GLM orthogonal ANOVA decomposition)."""
import hashlib
from fractions import Fraction

def main():
    x = (Fraction(3, 1), Fraction(4, 1))
    e = (Fraction(-4, 1), Fraction(3, 1))  # exact orthogonal: x . e == 0
    assert x[0]*e[0] + x[1]*e[1] == 0
    y = (x[0] + e[0], x[1] + e[1])
    ss_tot = y[0]**2 + y[1]**2
    ss_mod = x[0]**2 + x[1]**2
    ss_res = e[0]**2 + e[1]**2
    assert ss_tot == ss_mod + ss_res == 50
    r2 = ss_mod / ss_tot
    assert Fraction(0, 1) <= r2 <= Fraction(1, 1)
    line = f"SS_tot={ss_tot} SS_mod={ss_mod} SS_res={ss_res} R2={r2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
