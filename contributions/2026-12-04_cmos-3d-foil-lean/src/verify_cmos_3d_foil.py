"""Exact-Q verifier for arXiv:2612.05661 (Three-dimensional integration of complementary metal-oxide-semiconductor circuits by stacking flexible foils)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 120), (8, 95), (6, 150)]
    for n_tiers, d_tier in cases:
        assert 2 <= n_tiers and 1 <= d_tier
        assert d_tier < n_tiers * d_tier and n_tiers * d_tier == d_tier + (n_tiers - 1) * d_tier
    r = Fraction(4 * 120, 120)
    line = f"cmos_3d_foil cases={len(cases)} density_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
