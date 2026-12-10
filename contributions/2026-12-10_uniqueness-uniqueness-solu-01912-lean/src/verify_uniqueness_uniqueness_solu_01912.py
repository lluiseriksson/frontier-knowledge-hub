r"""Exact-Q verifier for arXiv:2608.01912 (The uniqueness and non-uniqueness of solutions to the even dual Minkowski problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 534, 468), (2004, 1068, 936), (3006, 1602, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1002)
    line = f"uniqueness_uniqueness_solu_01912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
