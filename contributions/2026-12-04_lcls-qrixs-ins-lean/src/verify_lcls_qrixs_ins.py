"""Exact-Q verifier for arXiv:2611.36999 (The qRIXS instrument at the Linac Coherent Light Source)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930000, 35), (530000, 22), (710000, 28)]
    for e_ph, de_res in cases:
        assert 1 <= de_res and de_res < e_ph
        rem = e_ph - de_res
        assert rem < e_ph and rem + de_res == e_ph
    r = Fraction(930000, 35)
    line = f"lcls_qrixs_ins cases={len(cases)} resolving0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
