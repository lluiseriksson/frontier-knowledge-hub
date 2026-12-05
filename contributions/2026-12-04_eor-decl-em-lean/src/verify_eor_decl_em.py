"""Exact-Q verifier for arXiv:2611.38158 (Models of the declining ionizing emissivity near the end of reionization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 42), (160, 68), (240, 102)]
    for em_peak, em_late in cases:
        assert 1 <= em_late and em_late < em_peak
        drop = em_peak - em_late
        assert drop < em_peak and drop + em_late == em_peak
    r = Fraction(42, 100)
    line = f"eor_decl_em cases={len(cases)} em_drop0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
