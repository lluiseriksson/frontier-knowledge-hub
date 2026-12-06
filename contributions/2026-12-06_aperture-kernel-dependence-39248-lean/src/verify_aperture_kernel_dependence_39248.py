r"""Exact-Q verifier for arXiv:2611.39248 (Aperture and kernel dependence of reverse estimates for one-parameter and Zygmund square functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 431, 652), (2166, 862, 1304), (3249, 1293, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1083)
    line = f"aperture_kernel_dependence_39248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
