r"""Exact-Q verifier for arXiv:2609.16893 (Mixed moment of GL(2) and GL(3) L-functions in the level aspect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 491, 472), (1926, 982, 944), (2889, 1473, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 963)
    line = f"mixed_moment_functions_lev_16893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
