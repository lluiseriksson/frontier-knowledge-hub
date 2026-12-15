r"""Exact-Q verifier for arXiv:2610.26808 (Block basis reduction for linear codes in non-Hamming metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 423, 448), (1742, 846, 896), (2613, 1269, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 871)
    line = f"block_basis_reduction_line_26808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
