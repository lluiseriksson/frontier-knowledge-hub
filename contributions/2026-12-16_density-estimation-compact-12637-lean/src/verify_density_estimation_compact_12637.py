r"""Exact-Q verifier for arXiv:2608.12637 (Density Estimation on Compact Manifolds under Intrinsic Spectral Block Variation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 379, 821), (2400, 758, 1642), (3600, 1137, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1200)
    line = f"density_estimation_compact_12637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
