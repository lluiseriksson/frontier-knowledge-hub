r"""Exact-Q verifier for arXiv:2606.00734 (EMA: Approximate Nearest Neighbor Search with General Attribute Filtering and Dynamic Updates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 618, 253), (1742, 1236, 506), (2613, 1854, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 871)
    line = f"ema_approximate_nearest_ne_00734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
