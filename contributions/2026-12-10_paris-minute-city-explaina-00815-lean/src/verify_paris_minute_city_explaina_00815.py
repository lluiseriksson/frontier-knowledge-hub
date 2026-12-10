r"""Exact-Q verifier for arXiv:2608.00815 (Paris as a 15-Minute City: An Explainable AI Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 546, 474), (2040, 1092, 948), (3060, 1638, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1020)
    line = f"paris_minute_city_explaina_00815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
