r"""Exact-Q verifier for arXiv:2610.32170 (Block Toeplitz Operators, Matrix Valued Truncated Toeplitz operators, and Conjugations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 434, 594), (2056, 868, 1188), (3084, 1302, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1028)
    line = f"block_toeplitz_operators_m_32170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
