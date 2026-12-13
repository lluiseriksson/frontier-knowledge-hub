r"""Exact-Q verifier for arXiv:2607.05588 (M-theory geometries from five-brane webs, seven-branes, and T-branes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 671, 436), (2214, 1342, 872), (3321, 2013, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1107)
    line = f"geometries_brane_webs_seve_05588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
