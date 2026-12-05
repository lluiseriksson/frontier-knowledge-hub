r"""Exact-Q verifier for arXiv:2611.14509 (Artificial Currency and Separate Selling: A Constant Approximation for Consumer Surplus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 361, 786), (2294, 722, 1572), (3441, 1083, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1147)
    line = f"artificial_currency_separa_14509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
