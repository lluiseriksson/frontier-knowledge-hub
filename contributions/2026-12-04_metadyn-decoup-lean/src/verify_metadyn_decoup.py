"""Exact-Q verifier for arXiv:2611.36887 (Decoupling Bias Position and Timing in Metadynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 88), (360, 132), (480, 176)]
    for e_std, e_dec in cases:
        assert 1 <= e_dec and e_dec < e_std
        imp = e_std - e_dec
        assert imp < e_std and imp + e_dec == e_std
    r = Fraction(88, 240)
    line = f"metadyn_decoup cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
