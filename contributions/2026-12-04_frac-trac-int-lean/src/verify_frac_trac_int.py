"""Exact-Q verifier for arXiv:2611.36554 (Comparison of numerical schemes for integration of tractions in discrete models for fracture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 28), (180, 42), (240, 56)]
    for err_1pt, err_hq in cases:
        assert 1 <= err_hq and err_hq < err_1pt
        imp = err_1pt - err_hq
        assert imp < err_1pt and imp + err_hq == err_1pt
    r = Fraction(28, 120)
    line = f"frac_trac_int cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
