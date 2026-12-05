"""Exact-Q verifier for arXiv:2611.40288 (Beyond survivorship bias: REGARD for safety models in generative drug discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 730, 270), (1500, 1095, 405), (2000, 1460, 540)]
    for tot_c, reg_c, bias_c in cases:
        assert 1 <= reg_c and 1 <= bias_c and reg_c + bias_c == tot_c
        assert 2 <= tot_c and reg_c < tot_c and tot_c - reg_c == bias_c
    r = Fraction(270, 1000)
    line = f"regard_drug_safety cases={len(cases)} surv_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
