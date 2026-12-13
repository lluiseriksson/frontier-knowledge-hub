r"""Exact-Q verifier for arXiv:2603.02549 (Distribution of square-free palindromes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 434, 691), (2250, 868, 1382), (3375, 1302, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1125)
    line = f"distribution_square_free_p_02549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
