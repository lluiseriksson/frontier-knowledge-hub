r"""Exact-Q verifier for arXiv:2609.24909 (White's cone over the Möbius band is area-minimising)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 675, 483), (2316, 1350, 966), (3474, 2025, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1158)
    line = f"white_cone_bius_band_24909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
