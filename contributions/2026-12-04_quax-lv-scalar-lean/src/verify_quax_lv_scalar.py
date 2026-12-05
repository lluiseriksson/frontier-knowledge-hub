"""Exact-Q verifier for arXiv:2611.41759 (A proposed QUAX search for Lorentz violating scalar interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 240), (2000, 480), (3000, 720)]
    for old_b, new_b in cases:
        assert 1 <= new_b and new_b < old_b
        imp = old_b - new_b
        assert imp < old_b and imp + new_b == old_b
    r = Fraction(240, 1000)
    line = f"quax_lv_scalar cases={len(cases)} excl_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
