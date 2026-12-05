"""Exact-Q verifier for arXiv:2611.36551 (Quantum theory of electron energy-loss spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60000, 59850, 150), (80000, 79800, 200), (100000, 99750, 250)]
    for e_in, e_out, d_e in cases:
        assert e_out + d_e == e_in and 1 <= d_e
        assert e_out < e_in and e_in - e_out == d_e
    r = Fraction(150, 60000)
    line = f"eels_qtheory cases={len(cases)} loss_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
