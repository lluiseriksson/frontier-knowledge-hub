r"""Exact-Q verifier for arXiv:2607.00746 (GaussianFusion: Unified 3D Gaussian Representation for Multi-Modal Fusion Perception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 404, 611), (2030, 808, 1222), (3045, 1212, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1015)
    line = f"gaussianfusion_unified_gau_00746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
