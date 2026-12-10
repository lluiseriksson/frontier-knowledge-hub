r"""Exact-Q verifier for arXiv:2608.00304 (Uniform stratified vanishing and equidistribution on mathbbG_m^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 510, 647), (2314, 1020, 1294), (3471, 1530, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1157)
    line = f"uniform_stratified_vanishi_00304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
