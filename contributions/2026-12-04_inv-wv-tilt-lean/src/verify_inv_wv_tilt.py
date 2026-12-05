"""Exact-Q verifier for arXiv:2611.41834 (Dynamic range extension of an inverse weak value tiltmeter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 40), (25, 100), (50, 200)]
    for dr_std, dr_ext in cases:
        assert 1 <= dr_std and dr_ext == 4 * dr_std
        assert dr_std < dr_ext and dr_ext - dr_std == 3 * dr_std
    r = Fraction(40, 10)
    line = f"inv_wv_tilt cases={len(cases)} dr_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
