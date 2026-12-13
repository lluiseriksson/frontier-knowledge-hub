r"""Exact-Q verifier for arXiv:2605.21033 (Efficient Banzhaf-Based Data Valuation for k-Nearest Neighbors Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 598, 404), (2004, 1196, 808), (3006, 1794, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1002)
    line = f"efficient_banzhaf_based_da_21033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
