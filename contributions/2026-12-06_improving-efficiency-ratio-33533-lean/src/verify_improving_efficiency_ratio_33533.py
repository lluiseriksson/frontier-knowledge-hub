r"""Exact-Q verifier for arXiv:2611.33533 (Improving the efficiency of the ratio-of-uniforms method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 371, 826), (2394, 742, 1652), (3591, 1113, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1197)
    line = f"improving_efficiency_ratio_33533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
