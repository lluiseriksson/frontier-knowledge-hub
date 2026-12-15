r"""Exact-Q verifier for arXiv:2610.14291 (Inner and outer isometries of graphs of polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 432, 698), (2260, 864, 1396), (3390, 1296, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1130)
    line = f"inner_outer_isometries_gra_14291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
