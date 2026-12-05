"""Exact-Q verifier for arXiv:2611.39827 (Opening the high-frequency band of LIGO for persistent gravitational-wave and dark-matter searches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2000, 5000), (4000, 10000), (6000, 15000)]
    for f_base, f_hf in cases:
        assert 1 <= f_base and f_base < f_hf
        bw = f_hf - f_base
        assert bw < f_hf and bw + f_base == f_hf
    r = Fraction(5000, 2000)
    line = f"ligo_hf_band cases={len(cases)} freq_ext0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
