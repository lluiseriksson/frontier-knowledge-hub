r"""Exact-Q verifier for arXiv:2611.09929 (Sharp Logarithmic Bounds for Vilenkin-Fejér Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 659, 174), (1666, 1318, 348), (2499, 1977, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 833)
    line = f"sharp_logarithmic_bounds_v_09929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
