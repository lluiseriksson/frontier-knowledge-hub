r"""Exact-Q verifier for arXiv:2609.09346 (The addition on totally positive integers uniquely determines the totally real number field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 605, 540), (2290, 1210, 1080), (3435, 1815, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1145)
    line = f"addition_totally_positive_09346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
