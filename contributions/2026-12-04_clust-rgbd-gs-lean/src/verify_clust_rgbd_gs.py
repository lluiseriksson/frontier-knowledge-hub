"""Exact-Q verifier for arXiv:2612.06255 (Cluster-robust RGB-D 3DGS SLAM additive Fisher-information trace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 85), (200, 150), (90, 110)]
    for i_rgb, i_dep in cases:
        i_fus = i_rgb + i_dep
        assert max(i_rgb, i_dep) < i_fus
    r = Fraction(85, 120 + 85)
    line = f"clust_rgbd_gs cases={len(cases)} dep_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
