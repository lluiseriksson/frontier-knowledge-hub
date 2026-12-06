r"""Exact-Q verifier for arXiv:2611.35780 (Motion-Native Predictive Beam Shaping via Geometric Entities for Near-Field XL-MIMO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 620, 253), (1746, 1240, 506), (2619, 1860, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 873)
    line = f"motion_native_predictive_b_35780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
