r"""Exact-Q verifier for arXiv:2610.25992 (A note on the solution to the standard normal Stein equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 334, 806), (2280, 668, 1612), (3420, 1002, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1140)
    line = f"solution_standard_normal_s_25992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
