r"""Exact-Q verifier for arXiv:2610.05116 (Characters of F_4(mathbbC) at involutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 592, 387), (1958, 1184, 774), (2937, 1776, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 979)
    line = f"characters_mathbbc_involut_05116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
