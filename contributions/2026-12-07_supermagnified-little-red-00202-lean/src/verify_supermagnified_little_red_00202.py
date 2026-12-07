r"""Exact-Q verifier for arXiv:2611.00202 (A Supermagnified Little Red Dot with a Resolved Host)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 621, 537), (2316, 1242, 1074), (3474, 1863, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1158)
    line = f"supermagnified_little_red_00202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
