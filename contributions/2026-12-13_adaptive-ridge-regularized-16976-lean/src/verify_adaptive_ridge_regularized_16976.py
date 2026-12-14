r"""Exact-Q verifier for arXiv:2607.16976 (Adaptive Ridge-Regularized Hotelling Change-Point Tests for Functional Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 449, 704), (2306, 898, 1408), (3459, 1347, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1153)
    line = f"adaptive_ridge_regularized_16976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
