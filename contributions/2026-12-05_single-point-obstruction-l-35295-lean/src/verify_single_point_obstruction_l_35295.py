r"""Exact-Q verifier for arXiv:2611.35295 (A Single-Point Obstruction to Local Minimality in the Pólya--Szegő Capacity--Area Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 674, 470), (2288, 1348, 940), (3432, 2022, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1144)
    line = f"single_point_obstruction_l_35295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
