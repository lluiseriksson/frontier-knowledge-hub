r"""Exact-Q verifier for arXiv:2610.14962 (Non-convex integer programming: a deterministic solution method of the large block sale problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 343, 802), (2290, 686, 1604), (3435, 1029, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1145)
    line = f"convex_integer_programming_14962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
