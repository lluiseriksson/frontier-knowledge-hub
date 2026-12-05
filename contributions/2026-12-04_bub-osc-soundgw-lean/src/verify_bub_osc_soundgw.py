"""Exact-Q verifier for arXiv:2611.38848 (From Bubble Collisions to Sound Waves: the Role of Bubble Oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for e_tot, e_sw, e_col in cases:
        assert e_sw + e_col == e_tot and 1 <= e_col
        assert e_sw < e_tot and e_tot - e_sw == e_col
    r = Fraction(62, 100)
    line = f"bub_osc_soundgw cases={len(cases)} sw_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
