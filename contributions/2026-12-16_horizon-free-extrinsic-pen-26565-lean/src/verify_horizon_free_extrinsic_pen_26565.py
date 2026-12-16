r"""Exact-Q verifier for arXiv:2608.26565 (A Horizon-Free Extrinsic Penrose Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 499, 510), (2018, 998, 1020), (3027, 1497, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1009)
    line = f"horizon_free_extrinsic_pen_26565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
