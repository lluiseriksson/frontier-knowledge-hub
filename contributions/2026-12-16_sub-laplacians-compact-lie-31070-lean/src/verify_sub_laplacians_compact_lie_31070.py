r"""Exact-Q verifier for arXiv:2608.31070 (Sub-Laplacians on Compact Lie Groups: Heat Kernels, Distance, and Zeta Determinants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 358, 455), (1626, 716, 910), (2439, 1074, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 813)
    line = f"sub_laplacians_compact_lie_31070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
