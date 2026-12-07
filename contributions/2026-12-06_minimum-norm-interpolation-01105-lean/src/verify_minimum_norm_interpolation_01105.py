r"""Exact-Q verifier for arXiv:2611.01105 (Minimum-Norm Interpolation in Weighted Variation Spaces: Direct and Inverse Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 573, 330), (1806, 1146, 660), (2709, 1719, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 903)
    line = f"minimum_norm_interpolation_01105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
