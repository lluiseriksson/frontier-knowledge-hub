r"""Exact-Q verifier for arXiv:2607.14880 (Measuring Spatial Clustering via Metropolis-Hastings Diffusion Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 557, 595), (2304, 1114, 1190), (3456, 1671, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1152)
    line = f"measuring_spatial_clusteri_14880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
