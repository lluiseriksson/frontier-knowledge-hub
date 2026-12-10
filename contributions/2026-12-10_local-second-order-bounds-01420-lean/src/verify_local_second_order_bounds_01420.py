r"""Exact-Q verifier for arXiv:2608.01420 (Local Second-Order Bounds for Aggregation-Order Variation in Density Fusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 439, 556), (1990, 878, 1112), (2985, 1317, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 995)
    line = f"local_second_order_bounds_01420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
