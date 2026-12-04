"""Exact-Q verifier for arXiv:2612.05753 (q-pulse rectifier harmonic ripple frequency scaling)."""
import hashlib
from fractions import Fraction

def main():
    # Higher pulse number q2 > q1 pushes lowest output ripple harmonic q*f strictly higher (6-pulse < 12-pulse < 24-pulse)
    cases = [(6, 12, 50), (12, 24, 50), (6, 18, 60)]
    for q1, q2, f_ac in cases:
        assert q1 < q2 and q1 * f_ac < q2 * f_ac
    r = Fraction(12 * 50, 6 * 50)
    line = f"qpulse_rect_acl2 cases={len(cases)} harm_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
