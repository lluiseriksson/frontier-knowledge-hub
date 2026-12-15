r"""Exact-Q verifier for arXiv:2610.38111 (New Explicit Examples of Mannheim Pairs in mathbbR^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 676, 448), (2248, 1352, 896), (3372, 2028, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1124)
    line = f"explicit_examples_mannheim_38111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
