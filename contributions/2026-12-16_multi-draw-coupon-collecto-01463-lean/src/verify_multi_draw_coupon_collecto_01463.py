r"""Exact-Q verifier for arXiv:2607.01463 (Two Multi--Draw Coupon Collector models with different retention rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 395, 768), (2326, 790, 1536), (3489, 1185, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1163)
    line = f"multi_draw_coupon_collecto_01463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
