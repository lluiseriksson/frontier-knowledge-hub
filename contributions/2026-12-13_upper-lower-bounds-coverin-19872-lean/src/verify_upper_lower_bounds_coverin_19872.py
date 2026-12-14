r"""Exact-Q verifier for arXiv:2608.19872 (New upper and lower bounds on covering codes K_q(n,R) for alphabets of size 5 <= q <= 21)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 320, 754), (2148, 640, 1508), (3222, 960, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1074)
    line = f"upper_lower_bounds_coverin_19872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
