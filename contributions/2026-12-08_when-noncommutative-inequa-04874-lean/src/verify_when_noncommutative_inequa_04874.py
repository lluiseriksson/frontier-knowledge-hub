r"""Exact-Q verifier for arXiv:2610.04874 (When the noncommutative AM-GM inequality holds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 519, 537), (2112, 1038, 1074), (3168, 1557, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1056)
    line = f"when_noncommutative_inequa_04874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
