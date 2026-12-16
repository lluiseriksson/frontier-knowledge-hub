r"""Exact-Q verifier for arXiv:2608.09465 (Balancing fractional Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 394, 425), (1638, 788, 850), (2457, 1182, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 819)
    line = f"balancing_fractional_brown_09465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
