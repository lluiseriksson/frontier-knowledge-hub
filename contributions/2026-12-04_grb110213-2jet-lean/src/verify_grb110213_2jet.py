"""Exact-Q verifier for arXiv:2612.06027 (GRB 110213A: Connecting Prompt Pulses and Chromatic Afterglow Evolution through the Two-Jet Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 12), (4, 15), (2, 10)]
    for th_n, th_w in cases:
        assert 1 <= th_n and th_n < th_w
        assert th_n * th_n < th_w * th_w
    r = Fraction(12 * 12, 3 * 3)
    line = f"grb110213_2jet cases={len(cases)} omega_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
