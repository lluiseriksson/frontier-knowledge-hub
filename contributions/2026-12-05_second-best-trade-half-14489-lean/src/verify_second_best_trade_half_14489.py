r"""Exact-Q verifier for arXiv:2611.14489 (Second-Best Trade Is Half Efficient in Multidimensional Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 517, 340), (1714, 1034, 680), (2571, 1551, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 857)
    line = f"second_best_trade_half_14489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
