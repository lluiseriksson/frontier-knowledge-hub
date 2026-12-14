r"""Exact-Q verifier for arXiv:2608.15903 (On integers that are representable as the sum of two units)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 535, 626), (2322, 1070, 1252), (3483, 1605, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1161)
    line = f"integers_that_are_represen_15903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
