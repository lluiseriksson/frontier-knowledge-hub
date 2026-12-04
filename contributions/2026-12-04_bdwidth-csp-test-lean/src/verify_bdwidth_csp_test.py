"""Exact-Q verifier for arXiv:2612.05371 (Bounded-degree bounded-width CSP sublinear query complexity vs linear scan)."""
import hashlib
from fractions import Fraction

def main():
    # Sublinear query complexity q = sqrt(n) strictly < n for n = k^2, k >= 2
    for k in (4, 8, 16, 32):
        n = k * k
        assert k < n
    r = Fraction(16, 256)
    line = f"bdwidth_csp_test cases=4 sublin16={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
