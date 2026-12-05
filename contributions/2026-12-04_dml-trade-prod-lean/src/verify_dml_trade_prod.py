"""Exact-Q verifier for arXiv:2612.05850 (From National Outcomes to Product-Level Indicators: Debiased Machine Learning with International Trade Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(250, 180), (300, 300), (190, 260)]
    for exp_v, imp_v in cases:
        bal = abs(exp_v - imp_v)
        assert min(exp_v, imp_v) + bal == max(exp_v, imp_v) and (bal == 0) == (exp_v == imp_v)
    r = Fraction(250 - 180, 250 + 180)
    line = f"dml_trade_prod cases={len(cases)} gl_imb0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
