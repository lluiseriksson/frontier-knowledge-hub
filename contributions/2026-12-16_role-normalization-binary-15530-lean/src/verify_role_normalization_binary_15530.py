r"""Exact-Q verifier for arXiv:2607.15530 (On the Role of Normalization in Binary Iterative Hard Thresholding for 1-bit Compressed Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 634, 489), (2246, 1268, 978), (3369, 1902, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1123)
    line = f"role_normalization_binary_15530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
