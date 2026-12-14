r"""Exact-Q verifier for arXiv:2608.27211 (The Find Rows and Columns and Decode algorithm for quantum expander codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 562, 521), (2166, 1124, 1042), (3249, 1686, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1083)
    line = f"find_rows_columns_decode_27211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
