"""Exact-Q audit for arXiv:2612.03648 (Dinh Dung):
Least squares sampling recovery of mixed smoothness classes beyond L_2:
exact logarithmic-exponent gap between Smolyak (d-1)*(r+1/2), plain random d*r,
and optimal hyperbolic-cross (d-1)*r exponents."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Dimension d = 4, mixed smoothness r = 3/2 (> 1/2):
    # Optimal log-exponent (d-1)*r = 9/2 < Smolyak (d-1)*(r + 1/2) = 6;
    # Also when d > 2r + 1 (e.g. d = 5, r = 3/2 -> 5 > 4), plain random d*r = 15/2 < Smolyak (d-1)*(r+1/2) = 8!
    d, r = Fraction(5), Fraction(3, 2)
    e_opt = (d - 1) * r
    e_rand = d * r
    e_smolyak = (d - 1) * (r + Fraction(1, 2))
    assert e_opt == Fraction(6) < e_rand == Fraction(15, 2) < e_smolyak == Fraction(8)
    checks.append(f"hyperbolic_cross_exp:opt={e_opt}<rand={e_rand}<smolyak={e_smolyak}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HYPERBOLIC_CROSS_SAMPLING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
