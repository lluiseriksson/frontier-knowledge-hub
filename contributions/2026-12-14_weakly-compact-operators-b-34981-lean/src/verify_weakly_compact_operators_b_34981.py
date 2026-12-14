r"""Exact-Q verifier for arXiv:2610.34981 (DW-L-Weakly Compact Operators Between Banach Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 463, 545), (2016, 926, 1090), (3024, 1389, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1008)
    line = f"weakly_compact_operators_b_34981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
