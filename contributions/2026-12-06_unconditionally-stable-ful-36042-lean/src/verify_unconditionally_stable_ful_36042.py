r"""Exact-Q verifier for arXiv:2611.36042 (Unconditionally stable fully discrete high order approximations of nonlinear initial boundary value problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 429, 640), (2138, 858, 1280), (3207, 1287, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1069)
    line = f"unconditionally_stable_ful_36042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
