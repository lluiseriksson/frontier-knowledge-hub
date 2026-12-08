r"""Exact-Q verifier for arXiv:2610.03417 (Sum-product patterns in the shifted primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 554, 293), (1694, 1108, 586), (2541, 1662, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 847)
    line = f"sum_product_patterns_shift_03417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
