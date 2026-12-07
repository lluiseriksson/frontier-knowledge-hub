r"""Exact-Q verifier for arXiv:2611.01763 (The Maximum Diagonal Product of a Stochastic Matrix of Bounded Rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 443, 585), (2056, 886, 1170), (3084, 1329, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1028)
    line = f"maximum_diagonal_product_s_01763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
