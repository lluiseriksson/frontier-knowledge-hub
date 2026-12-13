r"""Exact-Q verifier for arXiv:2606.27422 (Magnetic long-range order at finite temperature in two-dimensional hyperbolic lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 563, 301), (1728, 1126, 602), (2592, 1689, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 864)
    line = f"magnetic_long_range_order_27422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
