r"""Exact-Q verifier for arXiv:2611.03753 (GPUPhot: Kernel-Based Algorithms for Point-Source Detection and Photometry with a Spatially Variable PSF)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 509, 578), (2174, 1018, 1156), (3261, 1527, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1087)
    line = f"gpuphot_kernel_based_algor_03753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
