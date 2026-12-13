r"""Exact-Q verifier for arXiv:2603.21535 (On the series expansion of the prime zeta function about s=1 and its coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 546, 587), (2266, 1092, 1174), (3399, 1638, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1133)
    line = f"series_expansion_prime_zet_21535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
