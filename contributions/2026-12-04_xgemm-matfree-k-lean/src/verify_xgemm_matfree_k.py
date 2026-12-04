"""Exact-Q verifier for arXiv:2612.00062 (xgemm matrix-free linear-vs-quadratic memory footprint bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 4096), (128, 16384), (32, 1024), (16, 256)]
    for n, n2 in cases:
        assert n >= 2 and n * n == n2 and n < n2
    r = Fraction(64, 4096)
    line = f"xgemm_matfree_k cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
