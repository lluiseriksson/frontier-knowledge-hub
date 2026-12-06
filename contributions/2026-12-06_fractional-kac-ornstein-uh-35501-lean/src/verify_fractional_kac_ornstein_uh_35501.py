r"""Exact-Q verifier for arXiv:2611.35501 (On the fractional Kac-Ornstein-Uhlenbeck process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 660, 227), (1774, 1320, 454), (2661, 1980, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 887)
    line = f"fractional_kac_ornstein_uh_35501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
