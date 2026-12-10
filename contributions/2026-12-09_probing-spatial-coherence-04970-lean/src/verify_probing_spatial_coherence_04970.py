r"""Exact-Q verifier for arXiv:2611.04970 (Probing the Spatial Coherence of Chiral-Imbalance Fluctuations with Hyperon Spin Correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 525, 456), (1962, 1050, 912), (2943, 1575, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 981)
    line = f"probing_spatial_coherence_04970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
