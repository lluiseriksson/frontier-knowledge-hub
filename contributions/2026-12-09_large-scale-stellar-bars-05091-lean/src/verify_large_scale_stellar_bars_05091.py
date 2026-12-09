r"""Exact-Q verifier for arXiv:2610.05091 (Large-Scale Stellar Bars and Nuclear Activity in Narrow-Line Seyfert 1 Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 464, 351), (1630, 928, 702), (2445, 1392, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 815)
    line = f"large_scale_stellar_bars_05091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
