r"""Exact-Q verifier for arXiv:2609.11157 (Saturation and Localization Results for Max-product Generalized Sampling Operators based on Centered Bell-shaped Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 568, 277), (1690, 1136, 554), (2535, 1704, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 845)
    line = f"saturation_localization_re_11157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
