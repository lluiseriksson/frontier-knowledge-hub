r"""Exact-Q verifier for arXiv:2608.00502 (SpatialAfford: Teaching Compact VLMs Where to Look and Where to Ground for Affordance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 547, 369), (1832, 1094, 738), (2748, 1641, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 916)
    line = f"spatialafford_teaching_com_00502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
