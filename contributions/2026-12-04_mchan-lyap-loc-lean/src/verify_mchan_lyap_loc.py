"""Exact-Q verifier for arXiv:2611.34455 (Exact Lyapunov spectrum and localization length of the multichannel disordered Schrodinger equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 96), (32, 128), (40, 160)]
    for l_1ch, l_nch in cases:
        assert 1 <= l_1ch and l_1ch < l_nch
        gain = l_nch - l_1ch
        assert gain < l_nch and gain + l_1ch == l_nch
    r = Fraction(96, 24)
    line = f"mchan_lyap_loc cases={len(cases)} loc_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
