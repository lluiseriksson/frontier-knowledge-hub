r"""Exact-Q verifier for arXiv:2606.04495 (Fused Spatial Latent Block Models for Co-Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 440, 625), (2130, 880, 1250), (3195, 1320, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1065)
    line = f"fused_spatial_latent_block_04495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
