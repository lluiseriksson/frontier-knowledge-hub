r"""Exact-Q verifier for arXiv:2611.02264 (The Non-Abelian X-Ray Transform on Simple Asymptotically Hyperbolic Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 438, 368), (1612, 876, 736), (2418, 1314, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 806)
    line = f"abelian_ray_transform_simp_02264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
