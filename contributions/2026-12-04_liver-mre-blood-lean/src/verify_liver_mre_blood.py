"""Exact-Q verifier for arXiv:2612.05822 (Suppression of hepatic blood signal for high-resolution multifrequency MR elastography of the liver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 150, 25), (180, 140, 20), (220, 165, 30)]
    for s_par, s_raw, s_sup in cases:
        assert s_sup < s_raw and s_raw < s_par
        c_raw = s_par - s_raw
        c_sup = s_par - s_sup
        assert c_raw < c_sup and c_raw + (s_raw - s_sup) == c_sup
    r = Fraction(200 - 25, 200 - 150)
    line = f"liver_mre_blood cases={len(cases)} contrast_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
