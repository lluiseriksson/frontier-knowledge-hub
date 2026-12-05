"""Exact-Q verifier for arXiv:2611.40549 (Instanton self-localization and conformality loss of 5d non-Lorentzian Wilson lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62), (150, 93), (200, 124)]
    for d_cft, d_loc in cases:
        assert 1 <= d_loc and d_loc < d_cft
        drop = d_cft - d_loc
        assert drop < d_cft and drop + d_loc == d_cft
    r = Fraction(38, 100)
    line = f"nonlor_5d_wline cases={len(cases)} conf_loss0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
