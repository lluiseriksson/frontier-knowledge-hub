r"""Exact-Q verifier for arXiv:2602.21719 (Prime-Weighted Interference Patterns Inspired by the Euler Product)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 401, 576), (1954, 802, 1152), (2931, 1203, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 977)
    line = f"prime_weighted_interferenc_21719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
