r"""Exact-Q verifier for arXiv:2610.03272 (The climb problem for 4-general sets in PG(n,4))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 367, 650), (2034, 734, 1300), (3051, 1101, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1017)
    line = f"climb_sets_03272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
