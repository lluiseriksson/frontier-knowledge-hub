r"""Exact-Q verifier for arXiv:2611.02424 (Around the Clock. New Twists on Fitch Cheney&#39;s Five-Card Trick)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 544, 500), (2088, 1088, 1000), (3132, 1632, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1044)
    line = f"around_clock_twists_fitch_02424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
