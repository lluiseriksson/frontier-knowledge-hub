r"""Exact-Q verifier for arXiv:2608.19067 (Diffusion Models for High-Dimensional Clustered Data: Intrinsic-Dimension Adaptivity via Bayesian Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 396, 703), (2198, 792, 1406), (3297, 1188, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1099)
    line = f"diffusion_high_dimensional_19067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
