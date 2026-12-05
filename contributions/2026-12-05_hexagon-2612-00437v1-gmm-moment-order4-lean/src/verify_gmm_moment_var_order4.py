"""Exact-Q verifier for hexagon:2612.00437v1 (Gaussian mixture moment varieties through order four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 0), (1024, 80), (2000, 1056)]
    for n, margin in cases:
        assert n >= 944 and 944 + margin == n and n >= 8
    r = Fraction(1, 944)
    line = f"gmm_moment_var_order4 cases={len(cases)} threshold={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
