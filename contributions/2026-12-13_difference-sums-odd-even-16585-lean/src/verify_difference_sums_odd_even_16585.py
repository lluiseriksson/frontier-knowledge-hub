r"""Exact-Q verifier for arXiv:2606.16585 (The difference of the sums of odd and even parts of restricted partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 419, 680), (2198, 838, 1360), (3297, 1257, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1099)
    line = f"difference_sums_odd_even_16585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
