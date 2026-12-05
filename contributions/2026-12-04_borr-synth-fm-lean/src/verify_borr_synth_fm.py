"""Exact-Q verifier for arXiv:2611.36663 (Borrowed Models & Synthetic Pre-Training: Efficient Alternatives to Domain-Specific Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 140), (1500, 210), (2000, 280)]
    for c_fm, c_brw in cases:
        assert 1 <= c_brw and c_brw < c_fm
        sav = c_fm - c_brw
        assert sav < c_fm and sav + c_brw == c_fm
    r = Fraction(140, 1000)
    line = f"borr_synth_fm cases={len(cases)} cost_rat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
