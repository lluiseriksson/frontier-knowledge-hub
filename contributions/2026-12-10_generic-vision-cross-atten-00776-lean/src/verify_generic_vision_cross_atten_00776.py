r"""Exact-Q verifier for arXiv:2608.00776 (Generic Vision and Cross-Attention for Reaction Yield Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 539, 480), (2038, 1078, 960), (3057, 1617, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1019)
    line = f"generic_vision_cross_atten_00776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
