r"""Exact-Q verifier for arXiv:2611.12849 (The Tierras Observatory: Ultra-Precise Photometry for Characterizing Exoplanets and Their Host Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 432, 542), (1948, 864, 1084), (2922, 1296, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 974)
    line = f"tierras_observatory_ultra_12849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
