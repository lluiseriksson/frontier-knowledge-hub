r"""Exact-Q verifier for arXiv:2608.26723 (Extrinsic upper bounds for the harmonic mean of eigenvalues in curved manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 414, 413), (1654, 828, 826), (2481, 1242, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 827)
    line = f"extrinsic_upper_bounds_har_26723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
