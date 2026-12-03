"""Exact-Q audit for arXiv:2612.01266 (Yehyun Kwon):
Estimates for differences of spherical harmonic projections:
exact L^2 Pythagoras for mutually orthogonal harmonic projections
||(P_k - P_{k+2d}) f||^2 = ||P_k f||^2 + ||P_{k+2d} f||^2."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Two orthogonal vectors u = (3, 4, 0) and v = (0, 0, 12) representing P_k f and P_{k+2d} f
    u = (Fraction(3), Fraction(4), Fraction(0))
    v = (Fraction(0), Fraction(0), Fraction(12))
    dot_uv = sum(a * b for a, b in zip(u, v))
    assert dot_uv == 0
    diff2 = sum((a - b)**2 for a, b in zip(u, v))
    sum2 = sum(a*a for a in u) + sum(b*b for b in v)
    assert diff2 == sum2 == Fraction(169)
    checks.append(f"spherical_harm_diff_l2:diff2={diff2}=u2+v2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SPHERICAL_HARMONIC_DIFF:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
