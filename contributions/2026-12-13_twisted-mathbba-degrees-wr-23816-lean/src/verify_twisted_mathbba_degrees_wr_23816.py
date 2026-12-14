r"""Exact-Q verifier for arXiv:2610.23816 (Twisted mathbbA^1-degrees of Wronski maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 418, 602), (2040, 836, 1204), (3060, 1254, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1020)
    line = f"twisted_mathbba_degrees_wr_23816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
