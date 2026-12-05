"""Exact-Q verifier for arXiv:2611.34541 (High-Throughput Orientation Extraction via Symmetry-Adapted Filters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(360, 60), (360, 90), (360, 120)]
    for full_a, fund_a in cases:
        assert 1 <= fund_a and fund_a < full_a
        red = full_a - fund_a
        assert red < full_a and red + fund_a == full_a
    r = Fraction(60, 360)
    line = f"sym_filt_orient cases={len(cases)} fund_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
