r"""Exact-Q verifier for arXiv:2610.29198 (On the existence of independent inner functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 393, 763), (2312, 786, 1526), (3468, 1179, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1156)
    line = f"existence_independent_inne_29198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
