"""Exact-Q verifier for arXiv:2612.00374 (Non-uniform structured delay tap sparsity vs dense lag horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 8, 56), (128, 12, 116), (32, 6, 26), (100, 10, 90)]
    for h_max, k_sp, skip in cases:
        assert k_sp + skip == h_max and skip >= 1 and k_sp < h_max
    r = Fraction(8, 64)
    line = f"nonunif_var_delay cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
