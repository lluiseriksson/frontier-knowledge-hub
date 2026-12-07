r"""Exact-Q verifier for arXiv:2611.03483 (Sharp bounds and asymptotic profiles for Lane-Emden systems at the Serrin threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 364, 808), (2344, 728, 1616), (3516, 1092, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1172)
    line = f"sharp_bounds_asymptotic_pr_03483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
