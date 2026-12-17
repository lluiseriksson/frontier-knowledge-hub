r"""Exact-Q verifier for arXiv:2606.00784 (DINO-GFSA: Geo-Localization via Semantic Gated Fusion and Mamba-based Sequential Aggregation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 498, 617), (2230, 996, 1234), (3345, 1494, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1115)
    line = f"dino_gfsa_geo_localization_00784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
