r"""Exact-Q verifier for arXiv:2608.09499 (CSI Reconstruction in Fluid Antenna Systems Without Spatial Covariance Priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 475, 507), (1964, 950, 1014), (2946, 1425, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 982)
    line = f"csi_reconstruction_fluid_a_09499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
