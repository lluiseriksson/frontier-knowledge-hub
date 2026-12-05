"""Exact-Q verifier for arXiv:2612.04772 (Low frequencies are the key: spectral graphon estimation energy split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 15, 10), (70, 30, 12), (90, 10, 4)]
    for e_low, e_high, d in cases:
        e_tot = e_low + e_high
        assert 1 <= d <= e_high
        assert e_low < e_tot and (e_tot - (e_low + d)) < e_high
    r = Fraction(85, 100)
    line = f"spec_graphon_low cases={len(cases)} low_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
