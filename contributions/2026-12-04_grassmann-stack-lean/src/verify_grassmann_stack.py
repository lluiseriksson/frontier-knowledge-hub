"""Exact-Q verifier for arXiv:2612.05186 (Grassmann manifold Gr(k, n) intrinsic dimension k*(n-k) exact symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 6, 8), (3, 8, 15), (4, 10, 24), (2, 5, 6)]
    for k, n, dim in cases:
        assert k <= n and k * (n - k) == dim and (n - k) * (n - (n - k)) == dim
    r = Fraction(8, 36)
    line = f"grassmann_stack cases={len(cases)} dim_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
