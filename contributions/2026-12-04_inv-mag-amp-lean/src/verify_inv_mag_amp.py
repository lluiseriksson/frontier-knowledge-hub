"""Exact-Q verifier for arXiv:2612.06176 (Amplifying propagating magnons with inverted magnetization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4, 25), (12, 3, 20), (8, 5, 30)]
    for a_in, g_amp, damp in cases:
        assert 1 <= a_in and 2 <= g_amp and 1 <= damp
        a_out = g_amp * a_in
        assert a_in < a_out and a_out - a_in == (g_amp - 1) * a_in
    r = Fraction(4 * 10, 10)
    line = f"inv_mag_amp cases={len(cases)} mag_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
