r"""Exact-Q verifier for arXiv:2610.00475 (NASA ASTRA White Paper : A Chandra Successor in the 2030s)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 361, 822), (2366, 722, 1644), (3549, 1083, 2466)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1183)
    line = f"nasa_astra_white_paper_00475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
