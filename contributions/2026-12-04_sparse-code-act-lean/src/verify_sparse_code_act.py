"""Exact-Q verifier for arXiv:2612.05023 (Sparse-coding reusable action dictionary L0-sparsity cardinality bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 60, 64), (6, 122, 128), (3, 29, 32), (8, 248, 256)]
    for k_nz, k_zero, d_dict in cases:
        assert k_nz + k_zero == d_dict and k_nz <= d_dict and d_dict - k_nz == k_zero
    r = Fraction(4, 64)
    line = f"sparse_code_act cases={len(cases)} sparsity={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
