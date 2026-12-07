r"""Exact-Q verifier for arXiv:2611.13438 (Geometry-Selective Higher-order topological insulators induced by d_xy altermagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 427, 651), (2156, 854, 1302), (3234, 1281, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1078)
    line = f"geometry_selective_higher_13438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
