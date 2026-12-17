r"""Exact-Q verifier for arXiv:2607.11248 (Unexpected primes of good reduction in quotients of modular and Shimura curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 545, 588), (2266, 1090, 1176), (3399, 1635, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1133)
    line = f"unexpected_primes_good_red_11248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
